
# PythonClip

Automated video clipping tool using Whisper, ClipsAI, and FFmpeg.

## Features
- Transcribes video using OpenAI Whisper (via `whisperx`).
- Identifies viral clips using `clipsai`.
- Crops clips to 9:16 vertical format.
- Burns stylish captions (yellow text, black outline).

## Installation

This project uses `uv` for dependency management.

1.  Install dependencies:
    ```bash
    uv sync
    ```
    
    If you are not using `uv`, you can install dependencies manually:
    ```bash
    pip install clipsai ffmpeg-python openai-whisper python-magic-bin static-ffmpeg whisperx
    ```
    *Note: `whisperx` might require specific installation steps depending on your OS and CUDA version.*

## Usage

Run the script with your video file:

```bash
uv run process_video.py path/to/video.mp4
```

Or directly with python:

```bash
python process_video.py path/to/video.mp4
```

## Output

Generated clips will be saved in the current directory as `viral_short_1.mp4`, `viral_short_2.mp4`, etc.
Intermediate files (`temp_clip_*.mp4`, `captions_*.ass`) are automatically cleaned up.

## Troubleshooting

### Memory Errors
If you encounter `RuntimeError: mkl_malloc: failed to allocate memory`, try using a smaller Whisper model in `process_video.py`:
```python
transcriber = Transcriber(model_size="small") # or "medium"
```

### PyTorch/Pickle Errors
This script includes patches for PyTorch 2.6+ security changes (`weights_only=True`). If you see `_pickle.UnpicklingError`, ensure you are running the latest version of this script which adds necessary safe globals.
