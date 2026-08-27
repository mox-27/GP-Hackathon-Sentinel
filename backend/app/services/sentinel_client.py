import httpx
import logging
from fastapi import HTTPException
from app.core.config import settings
from app.schemas.camera import SentinelIngestResponse, SentinelCameraDTO
from typing import List

logger = logging.getLogger(__name__)

class SentinelClient:
    def __init__(self, base_url: str = settings.SENTINEL_API_BASE_URL, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def get_cameras(self) -> List[SentinelCameraDTO]:
        url = f"{self.base_url}/api/ingest"
        try:
            async with httpx.AsyncClient(timeout=self.timeout, follow_redirects=True) as client:
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()
                print(data)
                
                # Check if 'cameras' key is in response
                if "cameras" not in data:
                    logger.error("Sentinel API response missing 'cameras' field.")
                    raise HTTPException(status_code=502, detail="Sentinel camera discovery failed")

                validated_response = SentinelIngestResponse(**data)
                return validated_response.cameras

        except httpx.TimeoutException:
            logger.error("Timeout connecting to Sentinel API")
            raise HTTPException(status_code=504, detail="Sentinel camera discovery failed")
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error {e.response.status_code} from Sentinel API")
            raise HTTPException(status_code=502, detail="Sentinel camera discovery failed")
        except httpx.RequestError as e:
            logger.error(f"Connection error to Sentinel API: {e}")
            raise HTTPException(status_code=502, detail="Sentinel camera discovery failed")
        except ValueError as e: # Catch pydantic validation errors or JSON decode errors
            logger.error(f"Malformed response from Sentinel API: {e}")
            raise HTTPException(status_code=502, detail="Sentinel camera discovery failed")
