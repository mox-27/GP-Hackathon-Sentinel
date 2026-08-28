import asyncio
from app.services.intelligence.processor import event_processor
from datetime import datetime, timezone
import uuid

async def run():
    print("Starting processor...")
    event_processor.start()
    
    plate = "GJ01AB1234"
    print(f"Dispatching event for plate {plate} on Camera-6...")
    await event_processor.dispatch({
        "track_id": f"test-sess-1",
        "plate_text": plate,
        "plate_confidence": 0.95,
        "camera_id": "6",
        "stream_session_id": "test-sess",
        "class_name": "car",
        "detection_confidence": 0.85,
        "plate_detection_confidence": 0.90
    })
    
    await asyncio.sleep(1)
    print(f"Dispatching event for plate {plate} on Camera-13...")
    await event_processor.dispatch({
        "track_id": f"test-sess-2",
        "plate_text": plate,
        "plate_confidence": 0.92,
        "camera_id": "13",
        "stream_session_id": "test-sess",
        "class_name": "car",
        "detection_confidence": 0.88,
        "plate_detection_confidence": 0.91
    })

    await asyncio.sleep(2) # Wait for processing
    event_processor.stop()
    print("Done")

if __name__ == "__main__":
    asyncio.run(run())
