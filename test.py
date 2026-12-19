
import os
import time
import torch
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "YOLO26s_best.pt")
TEST_DATA_DIR = os.path.join(BASE_DIR, "test_data")
IMAGE_PATHS = [
    os.path.join(TEST_DATA_DIR, "img1.jpg"),
    os.path.join(TEST_DATA_DIR, "img2.jpg"),
    os.path.join(TEST_DATA_DIR, "img3.jpg"),
]
VIDEO_PATHS = [
    os.path.join(TEST_DATA_DIR, "video1.mp4"),
    os.path.join(TEST_DATA_DIR, "video2.mp4"),
]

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

for index, image_path in enumerate(IMAGE_PATHS, start=1):
    if not os.path.isfile(image_path):
        print(f"Image {index} skipped: not found at {image_path}")
        continue

    print(f"\nTesting image {index}: {os.path.basename(image_path)}")
    results = model.predict(
        source=image_path,
        conf=0.25,
        imgsz=640,
        device=device,
        save=True,
        project="outputs",
        name=f"image_test_{index}"
    )

    print("Detection completed!")

    for result in results:
        boxes = getattr(result, "boxes", None)
        if boxes is None:
            continue

        for box in boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            print(model.names[class_id], round(confidence, 2))


print("\nTesting video detection...")

for index, video_path in enumerate(VIDEO_PATHS, start=1):
    if not os.path.isfile(video_path):
        print(f"Video {index} skipped: not found at {video_path}")
        continue

    print(f"\nTesting video {index}: {os.path.basename(video_path)}")
    start_time = time.time()
    frame_count = 0

    results = model.predict(
        source=video_path,
        conf=0.25,
        imgsz=640,
        device=device,
        stream=True,
        save=True,
        project="outputs",
        name=f"video_test_{index}"
    )

    for result in results:
        frame_count += 1

    elapsed = time.time() - start_time
    average_fps = frame_count / elapsed if elapsed > 0 else 0

    print("Video testing completed!")
    print("Processed frames:", frame_count)
    print("Total time:", round(elapsed, 2), "seconds")
    print("Average FPS:", round(average_fps, 2))



