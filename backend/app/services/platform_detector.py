import re

# Platform detection patterns
TIKTOK_PATTERN = re.compile(
    r'(https?://)?(www\.)?([a-zA-Z0-9-]+\.)?tiktok\.com/.*', re.IGNORECASE
)
INSTAGRAM_PATTERN = re.compile(
    r'(https?://)?(www\.)?(instagr\.am|instagram\.com)/.*', re.IGNORECASE
)
YOUTUBE_PATTERN = re.compile(
    r'(https?://)?(www\.)?(youtube\.com|youtu\.be|music\.youtube\.com)/.*', re.IGNORECASE
)

def detect_platform(url: str) -> str:
    """
    Detects the platform of the given URL.
    Returns: 'tiktok', 'instagram', or 'youtube'
    Raises: ValueError if the platform is not supported.
    """
    if not url:
        raise ValueError("URL cannot be empty")
        
    url_lower = url.lower()
    
    if TIKTOK_PATTERN.match(url_lower):
        return "tiktok"
    elif INSTAGRAM_PATTERN.match(url_lower):
        return "instagram"
    elif YOUTUBE_PATTERN.match(url_lower):
        return "youtube"
    else:
        raise ValueError("Unsupported platform or invalid URL. Only TikTok, Instagram, and YouTube are supported.")
