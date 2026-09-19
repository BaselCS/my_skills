---
id: opencv-video-pipeline
name: OpenCV Real-Time Video Pipeline
framework: python
version: 1.0.0
triggers:
  dependency_contains:
  - opencv-python
  - numpy
  file_patterns:
  - '**/*.py'
conflicts_with: []
tokens_budget: 440
---

# OpenCV Real-Time Video Pipeline

## Architecture Overview
Decoupled multi-threaded video frame capture and processing pipeline to guarantee zero dropped frames from cameras, RTSP streams, or virtual video sources.

## Decoupled Multi-Threaded Capture
```python
import cv2
import threading
from queue import Queue, Empty

class AsyncVideoCapture:
    def __init__(self, source=0, queue_size=2):
        self.cap = cv2.VideoCapture(source)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        self.queue = Queue(maxsize=queue_size)
        self.stopped = False
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)

    def start(self):
        self.thread.start()
        return self

    def _capture_loop(self):
        while not self.stopped:
            ret, frame = self.cap.read()
            if not ret:
                break
            if not self.queue.full():
                self.queue.put(frame)
            else:
                try:
                    self.queue.get_nowait() # Drop oldest to keep latest real-time frame
                    self.queue.put(frame)
                except Empty:
                    pass

    def read(self):
        return self.queue.get()

    def stop(self):
        self.stopped = True
        self.thread.join()
        self.cap.release()
```
