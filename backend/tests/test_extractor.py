import pytest
from unittest.mock import patch
from app.services.extractor import ExtractorService
from app.models.schemas import VideoData

@pytest.fixture
def extractor():
    return ExtractorService()

@pytest.mark.asyncio
async def test_extract_info_youtube(extractor):
    mock_yt_info = {
        "id": "dQw4w9WgXcQ",
        "title": "Rick Astley - Never Gonna Give You Up",
        "thumbnail": "https://img.youtube.com/vi/dQw4w9WgXcQ/hqdefault.jpg",
        "duration": 212,
        "uploader": "RickAstleyVEVO",
        "formats": [
            {
                "format_id": "22",
                "ext": "mp4",
                "height": 720,
                "acodec": "aac",
                "vcodec": "h264",
                "filesize": 15000000,
                "url": "https://googlevideo.com/720p"
            },
            {
                "format_id": "18",
                "ext": "mp4",
                "height": 360,
                "acodec": "aac",
                "vcodec": "h264",
                "filesize": 8000000,
                "url": "https://googlevideo.com/360p"
            },
            {
                "format_id": "137", # Video only (1080p) - should be skipped because no acodec
                "ext": "mp4",
                "height": 1080,
                "acodec": "none",
                "vcodec": "h264",
                "filesize": 40000000,
                "url": "https://googlevideo.com/1080p_video_only"
            }
        ]
    }
    
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    with patch.object(ExtractorService, "_run_ytdl_extract", return_value=mock_yt_info) as mock_run:
        result = await extractor.extract_info(url)
        
        mock_run.assert_called_once_with(url)
        assert isinstance(result, VideoData)
        assert result.id == "dQw4w9WgXcQ"
        assert result.title == "Rick Astley - Never Gonna Give You Up"
        assert result.platform == "youtube"
        assert result.author == "RickAstleyVEVO"
        assert len(result.formats) == 3  # 1080p, 720p, and 360p (1080p supported via proxy audio merging)
        assert result.formats[0].quality == "1080p"
        assert result.formats[1].quality == "720p"
        assert result.formats[2].quality == "360p"

@pytest.mark.asyncio
async def test_extract_info_tiktok(extractor):
    # TikTok often returns a single download URL at the root level and empty format list in yt-dlp metadata
    mock_tiktok_info = {
        "id": "1234567890123456789",
        "title": "Funny Dancing Cat",
        "thumbnail": "https://tiktok.com/thumb.jpg",
        "duration": 15,
        "uploader": "catlover",
        "url": "https://tiktok.com/video.mp4",
        "height": 720,
        "ext": "mp4",
        "formats": []
    }
    
    url = "https://www.tiktok.com/@catlover/video/1234567890123456789"
    
    with patch.object(ExtractorService, "_run_ytdl_extract", return_value=mock_tiktok_info) as mock_run:
        result = await extractor.extract_info(url)
        
        mock_run.assert_called_once_with(url)
        assert result.platform == "tiktok"
        assert len(result.formats) == 1
        assert result.formats[0].quality == "720p"
        assert result.formats[0].url == "https://tiktok.com/video.mp4"

@pytest.mark.asyncio
async def test_extract_info_error(extractor):
    url = "https://www.youtube.com/watch?v=invalid"
    
    with patch.object(ExtractorService, "_run_ytdl_extract", side_effect=Exception("Video not available")):
        with pytest.raises(ValueError) as excinfo:
            await extractor.extract_info(url)
        assert "Gagal mengambil informasi video" in str(excinfo.value)
