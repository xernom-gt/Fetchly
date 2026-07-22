import re
from urllib.parse import urlparse

def validate_url(url: str) -> bool:
    """
    Validates if the given string is a syntactically valid HTTP/HTTPS URL.
    """
    if not url:
        return False
    try:
        parsed = urlparse(url.strip())
        return all([
            parsed.scheme in ("http", "https"),
            parsed.netloc,
            "." in parsed.netloc
        ])
    except Exception:
        return False

def sanitize_url(url: str) -> str:
    """
    Cleans and normalizes the input URL.
    - Strips whitespace.
    - Ensures it begins with a scheme (defaults to https if missing).
    """
    if not url:
        return ""
    
    cleaned = url.strip()
    
    # If no protocol is specified, default to https
    if not re.match(r'^https?://', cleaned, re.IGNORECASE):
        cleaned = "https://" + cleaned
        
    return cleaned
