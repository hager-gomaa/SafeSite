import os
import time
import torch
from ultralytics import YOLO

MODEL_PATH = "models/YOLO26s_best.pt"

torch.set_num_threads(2)

# Measure model loading time
load_start = time.time()

model = YOLO(MODEL_PATH)

load_time = time.time() - load_start

print(f"Model Loading Time: {load_time:.2f} seconds")

print("Model Classes:", model.names)
print("CUDA Available:", torch.cuda.is_available())


import psutil
import os

process = psutil.Process(os.getpid())

ram_mb = process.memory_info().rss / (1024 * 1024)

print(f"RAM Usage: {ram_mb:.2f} MB")


import psutil
import os
import time

process = psutil.Process(os.getpid())

start = time.time()
frame_count = 0
peak_ram = 0

results = model.predict(
    source="test_data/construction_video.mp4",
    conf=0.25,
    imgsz=640,
    device="cpu",
    stream=True,
    save=True,
    project="outputs",
    name="ram_test"
)

for result in results:
    frame_count += 1

    current_ram = process.memory_info().rss / (1024 * 1024)
    peak_ram = max(peak_ram, current_ram)

elapsed = time.time() - start

print("Frames:", frame_count)
print("Peak RAM:", round(peak_ram, 2), "MB")
print("Average FPS:", round(frame_count / elapsed, 2))

print("Starting second video test...")

start = time.time()
frame_count = 0

results = model.predict(
    source="test_data/construction_video.mp4",
    conf=0.25,
    imgsz=640,
    device="cpu",
    stream=True,
    save=False
)

for result in results:
    frame_count += 1

elapsed = time.time() - start

print("Second Test Frames:", frame_count)
print("Second Test Time:", round(elapsed, 2))
print("Second Test FPS:", round(frame_count / elapsed, 2))