# 🎙️ Voice Cloning Recipe Narrator (Hindi & Hinglish)

A local web app that clones a voice from a short audio clip and narrates recipe
text in Hindi or Hinglish, powered by Coqui XTTS-v2.

## ⚠️ Python version requirement

XTTS-v2 (`TTS==0.22.0`) supports **Python 3.9, 3.10, or 3.11 only**.
It will **not** install on Python 3.12+.

Check your version:
```bash
python --version
```

## Setup

### 1. Create a virtual environment (Python 3.11 recommended)

**macOS / Linux:**
```bash
python3.11 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**
```powershell
py -3.11 -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> **GPU (optional but faster):** The default `torch` installs the CPU build,
> which works fine but is slower. For an NVIDIA GPU, install the CUDA build of
> PyTorch from https://pytorch.org/get-started/locally/ instead.

### 3. Run the app
```bash
python app.py
```

The app opens automatically at **http://127.0.0.1:7860**.

## Usage

1. **Upload** a clean reference voice clip (6–30 seconds works best).
2. **Choose** Hindi or Hinglish input mode.
3. **Paste** your recipe transcript.
4. Click **Generate Narration**, then play or download the result.

## Notes

- **First run** downloads ~1.8 GB of model weights (one-time, then cached).
- **FFmpeg** may be required for some audio formats. Install via:
  - macOS: `brew install ffmpeg`
  - Ubuntu/Debian: `sudo apt install ffmpeg`
  - Windows: download from https://ffmpeg.org/download.html
- **License:** XTTS-v2 is released under the Coqui Public Model License (CPML),
  which is **non-commercial**. Review it before any commercial use.
- **Phone access:** set `share=True` in `app.py` for a temporary public link.