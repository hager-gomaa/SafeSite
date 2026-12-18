from collections import Counter
import math
from pathlib import Path
import tempfile

import cv2
from ultralytics import YOLO


WEIGHTS = Path(__file__).resolve().parent / "models" / "YOLO26s_best.pt"


def load_model():
    if not WEIGHTS.is_file():
        raise FileNotFoundError(f"Model weights not found: {WEIGHTS}")
    model = YOLO(str(WEIGHTS))
    if model.task != "detect":
        raise ValueError(f"Expected a detection model, got {model.task}")
    return model


def analyze_video(model, video_bytes, suffix, progress):
    """Track detections and retain sampled frames for human review."""
    counts = Counter()
    worker_ids = set()
    frames = []
    flagged_frames = 0
    frame_index = 0
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / ("input" + suffix)
        path.write_bytes(video_bytes)
        capture = cv2.VideoCapture(str(path))
        if not capture.isOpened():
            raise ValueError("The video could not be opened.")
        fps = capture.get(cv2.CAP_PROP_FPS)
        if not math.isfinite(fps) or fps <= 0:
            fps = 25
        total = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
        sample_interval = max(1, round(fps))
        last_sample = -sample_interval
        try:
            while True:
                ok, frame = capture.read()
                if not ok:
                    break
                result = model.track(frame, persist=True, tracker="bytetrack.yaml",
                                     conf=0.25, verbose=False)[0]
                labels = []
                if result.boxes is not None:
                    boxes = result.boxes
                    classes = boxes.cls.int().cpu().tolist()
                    ids = boxes.id.int().cpu().tolist() if boxes.id is not None else []
                    for index, class_id in enumerate(classes):
                        name = str(result.names[class_id])
                        counts[name] += 1
                        normalized = "".join(c for c in name.lower() if c.isalnum())
                        if normalized in {"person", "persons", "worker", "workers"} and index < len(ids):
                            worker_ids.add(ids[index])
                        if normalized.startswith("no") and normalized in {
                            "nohardhat", "nohelmet", "nosafetyvest", "novest", "nogloves",
                            "nomask", "noshoes", "noboots", "nogoggles"
                        }:
                            labels.append(name)
                if labels:
                    flagged_frames += 1
                if frame_index - last_sample >= sample_interval and len(frames) < 60:
                    ok, encoded = cv2.imencode(".jpg", result.plot())
                    if ok:
                        frames.append({"time": frame_index / fps, "labels": sorted(set(labels)),
                                       "image": encoded.tobytes()})
                        last_sample = frame_index
                frame_index += 1
                if total > 0 and frame_index % 10 == 0:
                    progress(min(frame_index / total, 1.0))
        finally:
            capture.release()
    if not frame_index:
        raise ValueError("No readable video frames were found.")
    progress(1.0)
    return {"frames_processed": frame_index, "duration": frame_index / fps,
            "worker_tracks": len(worker_ids), "class_counts": dict(counts),
            "flagged_frames": flagged_frames, "samples": frames}
