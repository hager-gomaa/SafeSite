
import os
import time
import torch
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "YOLO26s_best.pt")
IMAGE_PATH = os.path.join(BASE_DIR, "test_data", "test_image.jpg")

# Check model file
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Model file not found!")

# Use CPU
device = "cpu"
torch.set_num_threads(2)

print("Loading SafeSite model...")
start = time.time()

model = YOLO(MODEL_PATH)

print("Model loaded successfully!")
print("Loading time:", round(time.time() - start, 2), "seconds")

print("\nClasses:")
print(model.names)

print("\nCUDA available:", torch.cuda.is_available())
print("Selected device:", device)

print("\nTesting image detection...")

if not os.path.exists(IMAGE_PATH):
    raise FileNotFoundError(f"Test image not found: {IMAGE_PATH}")

results = model.predict(
    source=IMAGE_PATH,
    conf=0.25,
    imgsz=640,
    device="cpu",
    save=True,
    project="outputs",
    name="image_test"
)

print("Detection completed!")

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        print(model.names[class_id], round(confidence, 2))



import time

VIDEO_PATH = r"C:\Users\Sara\Downloads\SafaSite_Portability\test_data\construction_video.mp4"

print("\nTesting video detection...")

start_time = time.time()
frame_count = 0

results = model.predict(
    source=VIDEO_PATH,
    conf=0.25,
    imgsz=640,
    device="cpu",
    stream=True,
    save=True,
    project="outputs",
    name="video_test"
)

for result in results:
    frame_count += 1

elapsed = time.time() - start_time

print("\nVideo Testing Completed!")
print("Processed frames:", frame_count)
print("Total time:", round(elapsed, 2), "seconds")
print("Average FPS:", round(frame_count / elapsed, 2))



