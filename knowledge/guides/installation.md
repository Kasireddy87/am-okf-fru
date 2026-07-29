---
type: Tutorial
title: Installation
description: System and Python dependencies, and setup steps for the FRU kiosk.
resource: raw_sources/README.md
tags:
  - installation
  - setup
  - ubuntu
  - macos
timestamp: 2026-07-24T00:00:00Z
---

# Summary

Target/tested baseline is Ubuntu 24.04 LTS with Python 3.13 (V4L2 cameras).
Also developed on macOS (Apple Silicon, AVFoundation cameras) for local
iteration.

# System Dependencies

**Ubuntu 24.04** (Python 3.13 isn't in the default noble repos — add
`deadsnakes` first):

```bash
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt-get install python3.13 python3.13-venv python3.13-dev build-essential \
    libcups2-dev libusb-1.0-0 \
    libxcb-cursor0 libxcb-icccm4 libxcb-keysyms1  # required by PySide6's xcb platform plugin
```

**macOS** (Homebrew, local dev):

```bash
brew install python@3.13 cups
```

# Python Dependencies

```bash
pip install -r requirements.txt          # core + test deps
# or, with extras from pyproject.toml:
pip install -e ".[dev]"
```

Core packages: `PySide6`, `opencv-contrib-python-headless`, `numpy`, `PyYAML`,
`python-dotenv`, `onnx`, `onnxruntime`, `mediapipe`, `pyserial`,
`pyfingerprint`, `requests`, `python-escpos`, `pyusb`, `Pillow`, `pycups`
(non-Windows).

Optional: `nbis-py` for NFIQ2 fingerprint quality scoring.

# Setup Steps

```bash
git clone <repository-url>
cd am-fru-Video-Stream

python3.13 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

cp config.example.yaml config.yaml      # then edit for your setup
cp .env.example .env                     # optional: server creds / overrides
```

Place the model files (see [Models](../concepts/models.md)), then run the app
(see [Usage](usage.md)).

> `config.yaml` is git-ignored — it may hold environment-specific paths and
> server URLs.

# Related Concepts

- [Requirements](../concepts/requirements.md)
- [Models](../concepts/models.md)
- [Usage](usage.md)

# References

- README.md § Requirements, § Installation
