---
id: tensorrt-yolo-inference
name: TensorRT YOLO Real-Time Inference Pipeline
framework: python
version: 1.0.0
triggers:
  dependency_contains:
  - ultralytics
  - tensorrt
  file_patterns:
  - '**/*.py'
conflicts_with: []
tokens_budget: 432
---

# TensorRT YOLO Real-Time Inference Pipeline

## Architecture Overview
High-throughput, ultra-low latency edge object detection pipeline converting PyTorch YOLO models to TensorRT engine files with FP16/INT8 precision.

## Export Pipeline
```python
from ultralytics import YOLO

# 1. Load trained PyTorch checkpoint
model = YOLO("yolov8n.pt")

# 2. Export to optimized TensorRT Engine with half precision (FP16)
model.export(
    format="engine",
    device="0",
    half=True,
    workspace=4, # 4GB workspace
    simplify=True
)
```

## Async CUDA Stream Inference Pipeline
```python
import cv2
import torch
from ultralytics import YOLO

class TensorRTYoloDetector:
    def __init__(self, engine_path: str):
        self.model = YOLO(engine_path, task="detect")
        # Warmup GPU
        dummy = torch.zeros((1, 3, 640, 640), device="cuda:0", dtype=torch.float16)
        self.model(dummy)

    def detect_frame(self, frame):
        # Non-blocking CUDA execution
        results = self.model(frame, verbose=False, device="0", conf=0.45)
        return results[0].boxes
```

## Anti-Patterns & Memory Rules
- ❌ Avoid synchronous `torch.cuda.synchronize()` inside video frame loops.
- ❌ Avoid copying frames between Host (CPU) and Device (GPU) repeatedly; use unified CUDA pinned memory.
