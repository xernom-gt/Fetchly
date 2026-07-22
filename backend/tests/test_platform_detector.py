import pytest
from app.services.platform_detector import detect_platform

def test_detect_tiktok_urls():
    tiktok_urls = [
        "https://www.tiktok.com/@username/video/1234567890123456789",
        "https://tiktok.com/@username/video/1234567890123456789",
        "https://vm.tiktok.com/ZS1234567/",
        "https://vt.tiktok.com/ZS1234567/",
        "http://www.tiktok.com/@user/video/111"
    ]
    for url in tiktok_urls:
        assert detect_platform(url) == "tiktok"

def test_detect_instagram_urls():
    instagram_urls = [
        "https://www.instagram.com/p/C_123456789/",
        "https://www.instagram.com/reels/C_123456789/",
        "https://instagram.com/reel/C_123456789/",
        "https://instagr.am/p/C_123456/",
        "http://instagram.com/p/111"
    ]
    for url in instagram_urls:
        assert detect_platform(url) == "instagram"

def test_detect_youtube_urls():
    youtube_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtu.be/dQw4w9WgXcQ",
        "https://music.youtube.com/watch?v=abc123xyz",
        "http://youtube.com/v/dQw4w9WgXcQ"
    ]
    for url in youtube_urls:
        assert detect_platform(url) == "youtube"

def test_detect_unsupported_urls():
    unsupported = [
        "https://google.com",
        "https://twitter.com/user/status/123",
        "https://facebook.com/video.php?v=111",
        "random_text",
        ""
    ]
    for url in unsupported:
        with pytest.raises(ValueError) as excinfo:
            detect_platform(url)
        assert "Unsupported platform" in str(excinfo.value) or "URL cannot be empty" in str(excinfo.value)
