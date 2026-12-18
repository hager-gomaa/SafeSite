# SafeSite AI

SafeSite AI is a construction-site safety dashboard built with Streamlit and a fine-tuned YOLO object-detection model. It analyzes uploaded videos for PPE compliance and safety violations.

## Features

- Upload MP4, MOV, or AVI construction-site videos
- Detect workers and PPE classes
- Track temporary worker IDs across frames
- Report flagged frames and safety samples
- Run model and system checks with local test scripts

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For a CPU-only PyTorch installation:

```powershell
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

## Run

```powershell
streamlit run app.py
```

The model weights must be present at `models/YOLO26s_best.pt`.

## Project Files

- `app.py`: Streamlit web dashboard
- `video_analysis.py`: video processing and detection logic
- `test.py`: model and image/video smoke test
- `test_model.py`: model loading and video performance test
- `fine-tune-model.ipynb`: model fine-tuning notebook
