import pytest
from pydantic import ValidationError
from app.schemas.camera import SentinelCameraDTO, SentinelIngestResponse

def test_camera_missing_id():
    with pytest.raises(ValidationError):
        SentinelCameraDTO(number=1)

def test_camera_zero_values_allowed():
    # Zeros should be allowed as UNKNOWN/UNAVAILABLE per spec
    cam = SentinelCameraDTO(
        id="test",
        width=0,
        height=0,
        fps=0.0,
        bitrate_kbps=0,
        codec=""
    )
    assert cam.id == "test"
    assert cam.width == 0
    assert cam.fps == 0.0
    assert cam.codec == ""

def test_camera_missing_optional_fields():
    cam = SentinelCameraDTO(id="test")
    assert cam.id == "test"
    assert cam.width is None
    assert cam.live is None

def test_ingest_response_validation():
    data = {
        "cameras": [
            {"id": "c1", "width": 100},
            {"id": "c2"}
        ]
    }
    resp = SentinelIngestResponse(**data)
    assert len(resp.cameras) == 2
