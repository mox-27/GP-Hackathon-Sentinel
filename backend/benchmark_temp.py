import time
import os
import torch
import cv2
import numpy as np
from ultralytics import YOLO

def generate_dummy_image(size=(640, 640)):
    return np.random.randint(0, 255, (size[0], size[1], 3), dtype=np.uint8)

def benchmark_device(device_name, model_path, num_warmup=5, num_iters=50):
    print(f"\n--- Benchmarking on device: {device_name} ---")
    start_load = time.time()
    try:
        model = YOLO(model_path)
        if device_name != 'engine':
            model.to(device_name)
    except Exception as e:
        print(f"Failed to load model on {device_name}: {e}")
        return

    print(f"Model Load Time: {time.time() - start_load:.2f}s")
    
    dummy_img = generate_dummy_image()
    
    for _ in range(num_warmup):
        try:
            _ = model(dummy_img, verbose=False)
        except Exception as e:
            print(f"Warmup failed on {device_name}: {e}")
            return
            
    total_time = 0.0
    for _ in range(num_iters):
        start_infer = time.time()
        _ = model(dummy_img, verbose=False)
        total_time += (time.time() - start_infer)
        
    avg_latency = total_time / num_iters
    fps = 1.0 / avg_latency if avg_latency > 0 else 0
    
    print(f"Average Latency: {avg_latency*1000:.2f} ms")
    print(f"FPS: {fps:.2f}")
    
    if 'cuda' in device_name and torch.cuda.is_available():
        print(f"GPU Memory Allocated: {torch.cuda.memory_allocated() / (1024 ** 2):.2f} MB")
        
def run_benchmarks():
    model_path = os.path.join('/app', 'models', 'yolov8n.pt')
    if not os.path.exists(model_path):
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        model = YOLO('yolov8n.pt')
        model.save(model_path)
    
    print("Testing CPU Baseline...")
    benchmark_device('cpu', model_path)
    
    if torch.cuda.is_available():
        print("\nTesting GPU Acceleration (FP32)...")
        benchmark_device('cuda:0', model_path)
        
        trt_path = model_path.replace('.pt', '.engine')
        print(f"\nTesting TensorRT feasibility (Exporting to {trt_path})...")
        try:
            model = YOLO(model_path)
            model.export(format='engine', device='0', workspace=2)
            if os.path.exists(trt_path):
                benchmark_device('engine', trt_path)
        except Exception as e:
            print(f"TensorRT export encountered an error: {e}")
    else:
        print("\nCUDA is not available in Docker container. Ensure --gpus all is passed.")

if __name__ == "__main__":
    run_benchmarks()
