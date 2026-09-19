---
id: "tensorrt-yolo-inference"
name: "TensorRT YOLO Real-Time GPU Inference Pipeline"
framework: "python"
version: "1.0.0"
triggers:
  dependency_contains: ["tensorrt", "ultralytics", "cuda-python", "torch"]
  file_patterns: ["*tensorrt*.py", "*yolo*.py", "*detector*.py"]
conflicts_with: []
tokens_budget: 1200
---

# TensorRT YOLO Real-Time GPU Inference Pipeline

Production edge inference pipeline managing TensorRT engine lifecycle, explicit CUDA pinned memory allocation, asynchronous transfers, and multi-stream execution.

## Dependencies
```bash
pip install ultralytics tensorrt cuda-python opencv-python-headless numpy torch
```

## Model Export
```python
from ultralytics import YOLO

def export_yolo_to_tensorrt(weights_path: str = "yolov8n.pt", imgsz: int = 640):
    model = YOLO(weights_path)
    model.export(format="engine", device="0", half=True, workspace=4, imgsz=imgsz, simplify=True)
```

## Production Engine Wrapper
```python
import cv2
import numpy as np
import tensorrt as trt
import pycuda.driver as cuda
import pycuda.autoinit

class TensorRTYOLOInference:
    def __init__(self, engine_path: str, input_shape=(1, 3, 640, 640)):
        self.logger = trt.Logger(trt.Logger.WARNING)
        self.runtime = trt.Runtime(self.logger)
        with open(engine_path, "rb") as f:
            self.engine = self.runtime.deserialize_cuda_engine(f.read())
            
        self.context = self.engine.create_execution_context()
        self.stream = cuda.Stream()
        self.input_shape = input_shape
        self.host_inputs, self.cuda_inputs = [], []
        self.host_outputs, self.cuda_outputs = [], []
        self.bindings = []
        self._allocate_buffers()

    def _allocate_buffers(self):
        for i in range(self.engine.num_io_tensors):
            name = self.engine.get_tensor_name(i)
            shape = list(self.engine.get_tensor_shape(name))
            dtype = trt.nptype(self.engine.get_tensor_dtype(name))
            if shape[0] == -1: shape[0] = self.input_shape[0]
            
            size = trt.volume(shape)
            host_mem = cuda.pagelocked_empty(size, dtype)
            cuda_mem = cuda.mem_alloc(host_mem.nbytes)
            self.bindings.append(int(cuda_mem))
            
            if self.engine.get_tensor_mode(name) == trt.TensorIOMode.INPUT:
                self.host_inputs.append(host_mem)
                self.cuda_inputs.append(cuda_mem)
                self.context.set_input_shape(name, shape)
                self.context.set_tensor_address(name, int(cuda_mem))
            else:
                self.host_outputs.append(host_mem)
                self.cuda_outputs.append(cuda_mem)
                self.context.set_tensor_address(name, int(cuda_mem))

    def preprocess(self, image: np.ndarray) -> np.ndarray:
        h, w = self.input_shape[2], self.input_shape[3]
        resized = cv2.resize(image, (w, h), interpolation=cv2.INTER_LINEAR)
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        normalized = (rgb.astype(np.float32) / 255.0).transpose(2, 0, 1)
        return np.ascontiguousarray(np.expand_dims(normalized, axis=0), dtype=np.float32)

    def infer_async(self, image: np.ndarray) -> np.ndarray:
        blob = self.preprocess(image)
        np.copyto(self.host_inputs[0], blob.ravel())
        cuda.memcpy_htod_async(self.cuda_inputs[0], self.host_inputs[0], self.stream)
        self.context.execute_async_v3(stream_handle=self.stream.handle)
        cuda.memcpy_dtoh_async(self.host_outputs[0], self.cuda_outputs[0], self.stream)
        self.stream.synchronize()
        return self.host_outputs[0]

    def destroy(self):
        for mem in self.cuda_inputs + self.cuda_outputs: mem.free()
        del self.context
        del self.engine
```

## Anti-Patterns
- ❌ Do not allocate dynamic memory inside frame loops; allocate once in `__init__`.
- ❌ Always synchronize stream before reading host output arrays.
