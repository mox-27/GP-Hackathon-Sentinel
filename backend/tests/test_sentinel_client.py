import pytest
from unittest.mock import patch, MagicMock
from fastapi import HTTPException
import httpx
from app.services.sentinel_client import SentinelClient

@pytest.fixture
def mock_httpx_get():
    with patch("httpx.AsyncClient.get") as mock_get:
        yield mock_get

@pytest.mark.asyncio
async def test_get_cameras_success(mock_httpx_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "cameras": [
            {
                "id": "cam-1",
                "number": 1,
                "name": "Test Cam",
                "location": "Location 1",
                "live": True,
                "codec": "hevc",
                "width": 1920,
                "height": 1080,
                "fps": 25.0
            }
        ]
    }
    mock_httpx_get.return_value = mock_response

    client = SentinelClient()
    cameras = await client.get_cameras()
    
    assert len(cameras) == 1
    assert cameras[0].id == "cam-1"
    assert cameras[0].width == 1920

@pytest.mark.asyncio
async def test_get_cameras_missing_cameras_field(mock_httpx_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"something_else": []}
    mock_httpx_get.return_value = mock_response

    client = SentinelClient()
    with pytest.raises(HTTPException) as exc_info:
        await client.get_cameras()
    assert exc_info.value.status_code == 502
    assert exc_info.value.detail == "Sentinel camera discovery failed"

@pytest.mark.asyncio
async def test_get_cameras_timeout(mock_httpx_get):
    mock_httpx_get.side_effect = httpx.TimeoutException("Timeout")
    client = SentinelClient()
    with pytest.raises(HTTPException) as exc_info:
        await client.get_cameras()
    assert exc_info.value.status_code == 504
