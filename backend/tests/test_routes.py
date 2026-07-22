import pytest
from unittest.mock import patch, AsyncMock
from fastapi.testclient import TestClient
from fastapi import status
from app.main import app
from app.models.schemas import VideoData, VideoFormat

client = TestClient(app)

def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["status"] == "OK"
    assert "version" in data

def test_extract_video_invalid_url():
    response = client.post(
        "/api/extract",
        json={"url": "not-a-valid-url"}
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    data = response.json()
    assert data["success"] is False
    assert "Invalid URL" in data["error"]

@patch("app.api.routes.extractor_service.extract_info")
def test_extract_video_success(mock_extract):
    # Setup mock return value
    mock_video_data = VideoData(
        id="abc123",
        title="Test Video Title",
        thumbnail="https://example.com/thumb.jpg",
        duration=60,
        platform="youtube",
        author="uploader123",
        formats=[
            VideoFormat(
                quality="720p",
                format="mp4",
                filesize=1000000,
                url="https://example.com/720.mp4"
            )
        ]
    )
    # Since extract_info is an async function, mock it with an AsyncMock
    mock_extract.return_value = mock_video_data
    
    response = client.post(
        "/api/extract",
        json={"url": "https://www.youtube.com/watch?v=abc123xyz"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["success"] is True
    assert data["data"]["id"] == "abc123"
    assert data["data"]["title"] == "Test Video Title"
    assert data["data"]["formats"][0]["quality"] == "720p"
    
    mock_extract.assert_called_once_with("https://www.youtube.com/watch?v=abc123xyz")

@patch("app.api.routes.extractor_service.extract_info")
def test_extract_video_extraction_error(mock_extract):
    # Setup mock to raise a ValueError
    mock_extract.side_effect = ValueError("Unsupported platform or invalid URL.")
    
    response = client.post(
        "/api/extract",
        json={"url": "https://www.youtube.com/watch?v=invalid"}
    )
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    data = response.json()
    assert data["success"] is False
    assert "Extraction Error" in data["error"]
    assert "Unsupported platform" in data["detail"]
