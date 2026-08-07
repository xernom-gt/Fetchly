import asyncio
import logging
import re
from urllib.parse import quote, urlparse
from fastapi import APIRouter, HTTPException, status, Query, Request
from fastapi.responses import JSONResponse, StreamingResponse
from app.models.schemas import (
    ExtractRequest,
    ExtractResponse,
    ErrorResponse,
    HealthResponse
)
from app.services.extractor import ExtractorService
from app.utils.validators import validate_url, sanitize_url

logger = logging.getLogger("fetchly.routes")
router = APIRouter()
extractor_service = ExtractorService()

@router.post(
    "/extract",
    response_model=ExtractResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid URL or platform detection failed"},
        500: {"model": ErrorResponse, "description": "Extraction service failed"}
    }
)
async def extract_video(req: ExtractRequest, request: Request):
    """
    Endpoint to extract video information and download URLs from a given link.
    Supports TikTok, Instagram, and YouTube.
    For TikTok and Instagram, we rewrite download links to proxy through our backend.
    """
    # 1. Sanitize the URL
    url = sanitize_url(req.url)
    
    # 2. Validate URL syntax
    if not validate_url(url):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "success": False,
                "error": "Invalid URL",
                "detail": "The provided string is not a valid HTTP/HTTPS URL."
            }
        )

    # 3. Perform extraction
    try:
        data = await extractor_service.extract_info(url)
        
        # Rewrite formats for ALL platforms (YouTube, TikTok, Instagram) to download via our server proxy
        base_url = str(request.base_url).rstrip('/')
        
        # Create a safe, clean file name based on the video title
        # Replace non-word characters with underscore
        safe_title = re.sub(r'[^\w\-_\. ]', '_', data.title)
        # Remove consecutive underscores and spaces
        safe_title = re.sub(r'[\s_]+', '_', safe_title).strip('_')
        if not safe_title:
            safe_title = "video"
            
        for fmt in data.formats:
            filename = f"{safe_title}_{fmt.quality}.mp4"
            encoded_url = quote(url)
            encoded_fmt_id = quote(fmt.format_id or "")
            encoded_filename = quote(filename)
            
            # Replace CDN url with our backend streaming proxy url
            fmt.url = f"{base_url}/api/download?url={encoded_url}&format_id={encoded_fmt_id}&filename={encoded_filename}"
                
        return ExtractResponse(success=True, data=data)
    except ValueError as e:
        # Platform support error or invalid structure
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "success": False,
                "error": "Extraction Error",
                "detail": str(e)
            }
        )
    except Exception as e:
        # General unexpected failure
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "success": False,
                "error": "Internal Server Error",
                "detail": f"An unexpected error occurred: {str(e)}"
            }
        )

@router.get("/download")
async def download_proxy(
    url: str = Query(...),
    format_id: str = Query(None),
    filename: str = Query("video.mp4")
):
    """
    Proxies the download request by streaming bytes directly from a yt-dlp subprocess.
    Bypasses hotlinking protection (403 Access Denied) by fetching content on the server side.
    """
    # 1. Basic URL check to prevent general proxy abuse
    parsed = urlparse(url)
    allowed_domains = ["tiktok.com", "instagram.com", "youtube.com", "youtu.be"]
    domain = parsed.netloc.lower()
    
    is_allowed = any(d in domain for d in allowed_domains)
    if not is_allowed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Domain not allowed for proxy download"
        )

    # 2. Build yt-dlp subprocess command (forcing MP4 container format)
    cmd = ["yt-dlp", "-o", "-", "--quiet", "--no-warnings", "--merge-output-format", "mp4"]
    if "youtube.com" in domain or "youtu.be" in domain:
        cmd.extend(["--extractor-args", "youtube:player_client=android,web"])
    if format_id:
        cmd.extend(["-f", f"{format_id}+bestaudio/best"])
    cmd.append(url)

    # 3. Stream generator with retry logic for intermittent TikTok failures
    def stream_generator():
        import subprocess
        import time
        
        max_retries = 3
        for attempt in range(max_retries):
            process = None
            try:
                logger.info(f"Proxy stream attempt {attempt + 1}/{max_retries}: {' '.join(cmd)}")
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
                
                # Read the first chunk to verify the stream is working
                first_chunk = process.stdout.read(8192)
                if not first_chunk:
                    # Empty output — yt-dlp likely failed to extract
                    exit_code = process.wait()
                    stderr_data = process.stderr.read().decode()
                    logger.warning(f"Proxy stream attempt {attempt + 1} produced empty output (exit {exit_code}): {stderr_data[:200]}")
                    if attempt < max_retries - 1:
                        time.sleep(0.5)
                        continue
                    else:
                        logger.error(f"Proxy stream failed after {max_retries} attempts")
                        return
                
                # First chunk is valid — yield it and stream the rest
                yield first_chunk
                while True:
                    chunk = process.stdout.read(8192)
                    if not chunk:
                        break
                    yield chunk
                    
                process.wait()
                return  # Success — exit the retry loop
                
            except Exception as e:
                logger.exception(f"Error in proxy stream attempt {attempt + 1}")
                if attempt < max_retries - 1:
                    time.sleep(0.5)
                    continue
                return
            finally:
                if process:
                    try:
                        process.terminate()
                        process.wait()
                    except:
                        pass

    # 4. Stream response to client browser
    return StreamingResponse(
        stream_generator(),
        media_type="video/mp4",
        headers={
            "Content-Disposition": f"attachment; filename*=UTF-8''{quote(filename)}"
        }
    )

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Simple health check endpoint.
    """
    return HealthResponse(
        status="OK",
        version="1.0.0"
    )
