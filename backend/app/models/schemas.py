from typing import List, Optional
from pydantic import BaseModel, HttpUrl

class ExtractRequest(BaseModel):
    url: str

class VideoFormat(BaseModel):
    quality: str
    format: str
    filesize: Optional[int] = None  # Size in bytes, can be None if unknown
    url: str
    format_id: Optional[str] = None  # Raw format ID from yt-dlp for proxy download

class VideoData(BaseModel):
    id: str
    title: str
    thumbnail: Optional[str] = None
    duration: Optional[int] = None  # Duration in seconds
    platform: str
    author: Optional[str] = None
    formats: List[VideoFormat]

class ExtractResponse(BaseModel):
    success: bool = True
    data: VideoData

class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    detail: str

class HealthResponse(BaseModel):
    status: str
    version: str
