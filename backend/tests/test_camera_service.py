import pytest
from unittest.mock import AsyncMock, patch
from app.services.camera_service import CameraService
from app.schemas.camera import SentinelCameraDTO
from sqlalchemy.ext.asyncio import AsyncSession

@pytest.fixture
def mock_session():
    return AsyncMock(spec=AsyncSession)

@pytest.mark.asyncio
@patch("app.services.sentinel_client.SentinelClient.get_cameras")
async def test_sync_cameras_empty_response(mock_get_cameras, mock_session):
    mock_get_cameras.return_value = []
    
    service = CameraService(mock_session)
    result = await service.sync_cameras()
    
    assert result.total == 0
    assert result.inserted == 0
    assert result.updated == 0
    assert "Empty camera list received" in result.warnings
    # Repository should not be called
    mock_session.execute.assert_not_called()

@pytest.mark.asyncio
@patch("app.services.sentinel_client.SentinelClient.get_cameras")
async def test_sync_cameras_success(mock_get_cameras, mock_session):
    mock_get_cameras.return_value = [
        SentinelCameraDTO(id="1", name="Cam 1")
    ]
    
    service = CameraService(mock_session)
    # Mocking repository methods since they use session.execute directly
    with patch("app.repositories.camera.CameraRepository.upsert_cameras", new_callable=AsyncMock) as mock_upsert:
        mock_upsert.return_value = (1, 0)
        
        result = await service.sync_cameras()
        
        assert result.total == 1
        assert result.inserted == 1
        mock_upsert.assert_called_once()
