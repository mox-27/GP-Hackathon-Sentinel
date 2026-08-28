import asyncio
import httpx
import time
import argparse

API_BASE = "http://localhost:8000/api"
HEADERS = {"Authorization": "Bearer ADMIN"}

async def test_scale(num_cameras, duration=30):
    print(f"\n--- Starting Load Test with {num_cameras} Cameras ---")
    
    import sys
    sys.path.append('/app')
    from sqlalchemy import text
    from app.core.database import AsyncSessionLocal
    from app.repositories.camera import CameraRepository
    from app.schemas.camera import SentinelCameraDTO
    
    async with AsyncSessionLocal() as session:
        repo = CameraRepository(session)
        dtos = []
        for i in range(1, num_cameras + 1):
            dtos.append(SentinelCameraDTO(
                id=f"load-test-{i}",
                name=f"Load Test {i}",
                location="Test",
                rtsp_url="https://raw.githubusercontent.com/intel-iot-devkit/sample-videos/master/person-bicycle-car-detection.mp4"
            ))
        await repo.upsert_cameras(dtos)
        
    print(f"Injected {num_cameras} test cameras.")
    
    async with httpx.AsyncClient() as client:
        start_tasks = []
        for i in range(1, num_cameras + 1):
            cam_id = f"load-test-{i}"
            start_tasks.append(client.post(f"{API_BASE}/cameras/{cam_id}/stream/start", headers=HEADERS))
            
        resps = await asyncio.gather(*start_tasks)
        print(f"Start requests sent. Successes: {sum(1 for r in resps if r.status_code == 200)}")
        
        end_time = time.time() + duration
        while time.time() < end_time:
            health = await client.get("http://localhost:8000/health")
            if health.status_code == 200:
                data = health.json()
                stream_status = data.get("streaming", {})
                workers = stream_status.get("workers", {})
                
                running = sum(1 for w in workers.values() if w.get("state") == "RUNNING")
                fps_list = [w.get("fps", 0) for w in workers.values() if w.get("state") == "RUNNING"]
                avg_fps = sum(fps_list) / len(fps_list) if fps_list else 0
                
                print(f"[{duration - int(end_time - time.time())}s] Running Streams: {running}/{num_cameras} | Avg Stream FPS: {avg_fps:.1f}")
            
            await asyncio.sleep(5)
            
        print("Stopping streams...")
        stop_tasks = []
        for i in range(1, num_cameras + 1):
            cam_id = f"load-test-{i}"
            stop_tasks.append(client.post(f"{API_BASE}/cameras/{cam_id}/stream/stop", headers=HEADERS))
            
        await asyncio.gather(*stop_tasks)
        print("Test Complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cameras", type=int, required=True)
    parser.add_argument("--duration", type=int, default=30)
    args = parser.parse_args()
    
    asyncio.run(test_scale(args.cameras, args.duration))
