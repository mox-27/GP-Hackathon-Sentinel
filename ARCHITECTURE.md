# Sentinel Architecture

Sentinel is a completely decoupled, event-driven, hardware-accelerated computer vision platform designed to ingest RTSP camera streams, perform highly optimized inference (Vehicle Detection & ANPR), and expose correlated intelligence to a React/FastAPI frontend.

## High-Level Pipeline

```mermaid
flowchart TD
    subgraph Edge / Camera Network
        C1[Camera 1 RTSP] -->|H.264/H.265| Ingest
        C2[Camera 2 RTSP] -->|H.264/H.265| Ingest
        CN[Camera N RTSP] -->|H.264/H.265| Ingest
    end

    subgraph Sentinel Python Backend (Docker)
        Ingest[FFmpeg Client] -->|Raw BGR| FQ[Frame Queue]
        
        subgraph AI Subsystem (GPU Accelerated)
            MR[Model Registry Singleton]
            MR -.->|Provides Model Ref| YV[YOLOv8 Vehicle Tracker]
            MR -.->|Provides Model Ref| YP[YOLOv8 Plate Detector]
            MR -.->|Provides Model Ref| OCR[EasyOCR Engine]
            
            FQ -->|5 FPS Sample| YV
            YV -->|Track Box| YP
            YP -->|Plate Box| OCR
        end
        
        OCR -->|Observation Event| EP[Event Processor]
        
        subgraph Intelligence Subsystem
            EP -->|Correlates| DB[(PostgreSQL)]
            EP -->|Watchlist Match| Alerts[Alert Engine]
            Alerts -->|Generates| DB
        end
    end

    subgraph Sentinel Frontend (React + Vite)
        DB -->|REST API| Dashboard[Operations Dashboard]
        DB -->|REST API| Timeline[Vehicle Timeline]
        DB -->|REST API| Search[Plate Search]
    end
```

## System Components

### 1. Ingestion Layer (`FFmpegRTSPClient`)
- Interfaces directly with RTSP/HLS camera streams.
- Converts video streams to normalized, uncompressed 3-channel BGR numpy arrays.
- Gracefully handles stream disconnects with exponential backoff.

### 2. Stream Management (`CameraWorker`)
- Spawns asynchronous worker loops for each camera.
- Queues frames into a decoupled `FrameQueue`, automatically dropping stale frames to prevent memory leaks and preserve real-time latency.

### 3. AI Inference (`AIProcessor` & `ModelRegistry`)
- Runs a fixed 5 FPS inference loop (configurable) across all cameras to ensure predictable GPU load.
- Uses a **Singleton Pattern** (`ModelRegistry`) to load AI weights into VRAM exactly once, allowing 10+ cameras to share the same model instances safely via PyTorch thread-locking.
- **Tracker**: Uses `ByteTrack` (IoU + Kalman filtering) to securely track objects across dropped frames without failing OpenCV optical flow assertions.

### 4. ANPR Pipeline
- Detects the vehicle crop.
- Detects the license plate within the crop using `yolov8n-plate`.
- Extracts the plate image (bypassing aggressive CV2 normalization so the neural network can handle native contrast).
- Applies `EasyOCR` to read text.
- Applies Regex Normalization to parse standard formats (e.g., Indian plates).

### 5. Event Correlation & Database
- Asynchronously processes intelligence using the `EventProcessor`.
- Relates a `Camera ID` -> `Stream Session` -> `Track ID` -> `Event ID` -> `Alert`.
- PostgreSQL acts as the single source of truth for the Dashboard.

## Hardware Optimization (Phase 9 Results)
- **CPU vs GPU**: GPU (RTX 2050) measured at ~54 FPS inference, CPU measured at ~11 FPS.
- **Capacity**: System stable up to 10 simultaneous HD RTSP streams running at a 5 FPS sampling rate.
