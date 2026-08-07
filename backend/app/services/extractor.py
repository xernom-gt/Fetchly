import asyncio
import logging
from typing import List, Dict, Any, Optional
import yt_dlp
from app.models.schemas import VideoData, VideoFormat
from app.services.platform_detector import detect_platform

logger = logging.getLogger("fetchly.extractor")

class ExtractorService:
    def __init__(self):
        # yt-dlp configuration options for extracting metadata only
        self.ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            "noplaylist": True,
            "extractor_args": {
                "youtube": {
                    "player_client": ["android", "web"]
                }
            }
        }

    async def extract_info(self, url: str) -> VideoData:
        """
        Extracts video metadata and formats from a given URL using yt-dlp.
        Runs yt-dlp in a separate thread to prevent blocking the async event loop.
        """
        # First, detect platform to validate it's supported
        platform = detect_platform(url)
        
        loop = asyncio.get_event_loop()
        max_retries = 3
        last_error = None
        info_dict = None
        
        # Player client fallbacks for retries on YouTube
        yt_client_fallbacks = [
            ["android", "web"],
            ["mweb", "android"],
            ["web"]
        ]
        
        for attempt in range(max_retries):
            try:
                # Differentiates player clients per attempt if platform is YouTube
                opts = dict(self.ydl_opts)
                if platform == "youtube":
                    clients = yt_client_fallbacks[min(attempt, len(yt_client_fallbacks) - 1)]
                    opts["extractor_args"] = {"youtube": {"player_client": clients}}

                # Run the synchronous yt-dlp call in a thread pool
                info_dict = await loop.run_in_executor(
                    None, self._run_ytdl_extract, url, opts
                )
                if info_dict:
                    break
            except Exception as e:
                last_error = e
                logger.warning(f"yt-dlp extraction attempt {attempt + 1} failed: {str(e)}")
                if attempt < max_retries - 1:
                    await asyncio.sleep(0.5)  # Wait 500ms before retrying

        if not info_dict:
            raw_err = str(last_error) if last_error else "No video information found."
            logger.error(f"yt-dlp extraction failed after {max_retries} attempts: {raw_err}")
            
            # Format raw yt-dlp error messages into clean, user-friendly text
            if "Instagram" in raw_err and ("empty media response" in raw_err or "not granting access" in raw_err):
                error_msg = "Video Instagram ini bersifat privat atau memerlukan login. Pastikan postingan publik."
            elif "Sign in to confirm" in raw_err or "bot" in raw_err:
                error_msg = "YouTube meminta konfirmasi login/bot protection. Silakan coba link video publik lainnya."
            elif "Private video" in raw_err or "Video unavailable" in raw_err:
                error_msg = "Video ini bersifat privat atau tidak lagi tersedia."
            else:
                error_msg = f"Gagal mengambil informasi video: {raw_err}"
                
            raise ValueError(error_msg)

        # Parse extracted info into Pydantic models
        video_id = info_dict.get("id", "")
        title = info_dict.get("title", "Untitled Video")
        thumbnail = info_dict.get("thumbnail")
        duration = info_dict.get("duration")
        
        # Determine author/uploader
        author = info_dict.get("uploader") or info_dict.get("artist") or info_dict.get("creator") or info_dict.get("channel")
        
        # Parse available formats
        formats = self._parse_formats(info_dict, platform)

        return VideoData(
            id=str(video_id),
            title=title,
            thumbnail=thumbnail,
            duration=int(duration) if duration is not None else None,
            platform=platform,
            author=author,
            formats=formats
        )

    def _run_ytdl_extract(self, url: str, opts: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Synchronous wrapper for yt-dlp info extraction."""
        use_opts = opts if opts is not None else self.ydl_opts
        with yt_dlp.YoutubeDL(use_opts) as ydl:
            return ydl.extract_info(url, download=False)

    def _parse_formats(self, info_dict: Dict[str, Any], platform: str) -> List[VideoFormat]:
        """
        Parses and filters yt-dlp formats list.
        Only keeps formats that have both video and audio (pre-merged) to allow direct browser download,
        or handles platform-specific quirks (e.g. TikTok, Instagram, YouTube).
        """
        raw_formats = info_dict.get("formats", [])
        parsed_formats = []
        seen_qualities = set()

        # Some platforms like TikTok/Instagram might only return one or two formats, or direct url at root
        if not raw_formats and info_dict.get("url"):
            # Fallback if no formats array but direct URL exists
            # Determine height/quality if possible
            height = info_dict.get("height")
            quality = f"{height}p" if height else "720p"
            parsed_formats.append(
                VideoFormat(
                    quality=quality,
                    format=info_dict.get("ext", "mp4"),
                    filesize=info_dict.get("filesize"),
                    url=info_dict["url"],
                    format_id=info_dict.get("format_id")
                )
            )
        # Sort raw_formats to prioritize universally compatible H.264/AVC codecs over H.265/ByteVC1/AV1
        def codec_preference(f):
            vcodec = str(f.get("vcodec", "")).lower()
            fmt_id = str(f.get("format_id", "")).lower()
            if "h264" in vcodec or "avc" in vcodec or "h264" in fmt_id or fmt_id == "download":
                return 2  # Universal H.264 / AVC
            if "bytevc1" in fmt_id or "h265" in vcodec or "hevc" in vcodec or "av01" in vcodec:
                return 0  # H.265 / HEVC (requires Windows extensions)
            return 1

        sorted_raw_formats = sorted(raw_formats, key=codec_preference, reverse=True)

        for f in sorted_raw_formats:
            # We need format with direct url
            url = f.get("url")
            if not url:
                continue

            vcodec = f.get("vcodec")
            # Skip audio-only formats (where vcodec is missing or 'none')
            if not vcodec or vcodec == "none":
                continue

            # Determine height/resolution
            height = f.get("height")
            if not height:
                # Try parsing resolution string if height is not present
                resolution = f.get("resolution") or ""
                match = re.search(r'(\d+)x(\d+)', resolution)
                if match:
                    height = int(match.group(2))
            
            if not height:
                # Default fallback
                height = 360
                
            quality = f"{height}p"
             
            # To avoid duplicates of the same resolution (e.g., multiple 720p streams),
            # we keep the one with the higher bitrate or filesize if available, or just the first one.
            if quality in seen_qualities:
                continue
                
            seen_qualities.add(quality)
            
            # Determine file extension/format
            ext = f.get("ext", "mp4")

            parsed_formats.append(
                VideoFormat(
                    quality=quality,
                    format=ext,
                    filesize=f.get("filesize") or f.get("filesize_approx"),
                    url=url,
                    format_id=f.get("format_id")
                )
            )

        # Sort formats by H.264 compatibility first, then resolution descending (e.g., 1080p, 720p, 480p)
        def get_sort_key(fmt: VideoFormat) -> tuple:
            fmt_id = str(fmt.format_id or "").lower()
            is_h264 = 1 if ("h264" in fmt_id or fmt_id == "download") else 0
            try:
                height_num = int(fmt.quality.replace("p", ""))
            except ValueError:
                height_num = 0
            return (is_h264, height_num)

        parsed_formats.sort(key=get_sort_key, reverse=True)
        return parsed_formats

# Import re inside function/file if not done globally
import re
