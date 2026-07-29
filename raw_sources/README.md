# FRU — Biometric Capture & Recognition Kiosk

A PySide6 (Qt) desktop kiosk that runs a hands-free biometric check-in flow:
a **motorised camera rig** finds and centres a visitor's face, recognises them,
captures preview images, scans a fingerprint, and prints a badge — all driven by
process-isolated camera and sensor workers so USB, native ML libraries, and the
Qt UI never fight over the same process.

It runs in two modes:

- **Server mode** — identification and enrolment go through the FRU REST API
  (`fru_api_client.py`).
- **Diagnostic mode** — fully offline, using a local SQLite face/session store
  (`database.py`). Falls back to this automatically when the server is
  unreachable.

> Target/tested baseline: **Ubuntu 24.04 LTS, Python 3.13** (V4L2 cameras). Also
> developed on macOS (Apple Silicon, AVFoundation cameras) for local iteration.

---

## Architecture

The app is multi-process by design. The Qt UI lives in the main process; each
camera and the fingerprint sensor run in their own OS process and communicate
over `multiprocessing.Pipe` (commands) and a shared-memory ring buffer (frames).

```
                          ┌─────────────────────────────┐
                          │   main.py  (PySide6 Qt UI)   │
                          │  session flow / kiosk screens│
                          └──────┬───────────────┬───────┘
                 Pipe + shared   │               │  Pipe
                 memory frames   │               │
              ┌──────────────────▼───┐     ┌─────▼────────────────┐
              │ camera_process.py     │     │ fingerprint_process.py│
              │  CameraWorker (face)  │     │  FingerprintWorker    │
              │  • ring-buffer frames │     │  • ZFM/PyFingerprint  │
              │  • face recognition   │     │  • NFIQ2 quality gate │
              │  • motor + tracker    │     └───────────────────────┘
              └───┬───────────┬───────┘
                  │           │
        ┌─────────▼──┐   ┌────▼─────────────────┐
        │  motor/    │   │  HC-SR04 ultrasonic   │
        │ Arduino    │   │ presence gate + YuNet │
        │ tilt rig   │   │ fallback (detectors/) │
        └────────────┘   └───────────────────────┘
                  │
        ┌─────────▼──────────────────────────┐
        │ face_recognition_pipeline.py        │
        │  auraface (512-d ArcFace) or        │
        │  sface (128-d, cv2.FaceRecognizerSF)│
        │  → server API  OR  SQLite (diag)    │
        └─────────────────────────────────────┘
```

The face camera worker drives the motor: `auto_sweep_cycle` sweeps the rig
top→bottom on a timer while the HC-SR04 ultrasonic sensor gates presence
(YuNet is only a fallback face-in-frame check when the sensor is stale/
disabled). On **LOCK** it auto-fires the 3-image capture, parks the rig, then
triggers fingerprint capture and badge printing.

---

## Features

- **Motorised face tracking** — Arduino NEMA23 ball-screw tilt rig (`motor/`),
  with soft-limit corridor, auto-return-to-park, watchdog, and a mock controller
  fallback when no hardware is present. `auto_sweep_cycle` sweeps the rig
  top→bottom; presence is gated by an HC-SR04 ultrasonic sensor (YuNet is
  only a fallback face check if the sensor is stale/disabled) — no
  neural-net person detector is in the live loop.
- **Face recognition** with two configurable embedder backends (must match
  whichever the server side is configured for):
  - `auraface` — ArcFace-style 512-d embeddings (ONNX).
  - `sface` — 128-d embeddings via `cv2.FaceRecognizerSF` (native OpenCV).
  - Detection is YuNet/SCRFD in both cases, matching the server's own
    enrolment pipeline. Per-stage overrides (`detector_backend` /
    `embedder_backend`) available.
- **Server / diagnostic modes** — FRU REST API or offline SQLite, with automatic
  fallback.
- **Multi-camera capture** — each camera in its own process; frames streamed to
  the UI via a lock-free shared-memory ring buffer.
- **Fingerprint capture** — sensor isolated in its own process; quality grading
  via NBIS/NFIQ2 (`fingerprintquality.py`, optional `nbis-py`).
- **Badge printing** — ESC/POS + CUPS (Linux) / direct-USB (macOS) with QR
  codes. Either route **every category to one printer** (`single_printer_mode:
  true`, default in the shipped config) or give **each category its own
  dedicated printer** (`single_printer_mode: false` → VVIP / VIP / GENERAL /
  STAFF each print on a different device).
- **QR fallback** — scans a booking QR when face recognition can't identify a
  visitor.
- **Hardware health monitoring** — polls the motor rig (motor + ESP32/serial
  link), each camera, the fingerprint sensor, and the display once a second and
  reports any device going DOWN/RECOVERED (`health_monitor.py`). When `enabled`,
  a fault is logged *and* raised as a red banner across the top of the UI naming
  what failed (e.g. "Camera 2 not responding"), visible on every page. Detection
  is debounced, so a single dropped poll won't flap it; recovery is soft — the
  banner clears itself once every device reads healthy again. A display fault is
  logged, though a banner naturally can't help there. **Off by default**
  (`enabled: false`).
  *Warn-only today: a fault does **not** stop the machine.* Halting the rig is
  the next phase, behind the `enforce_halt` gate — that flag is currently read
  and logged but **not yet implemented**.
- **Config & logging** — YAML/JSON config with dot-access and `.env` overrides.

---

## Requirements

- **Python 3.13** on **Ubuntu 24.04 LTS** (target baseline); Python 3.13 on macOS also works for local dev
- A webcam (V4L2 on Linux, AVFoundation on macOS)
- *(optional)* Arduino tilt-rig over USB serial — without it, a mock motor is used
- *(optional)* PyFingerprint-compatible fingerprint sensor over serial
- *(optional)* CUPS-managed printer for badges

### System dependencies

```bash
# Ubuntu 24.04 (target platform) — Python 3.13 isn't in the default noble
# repos, so add deadsnakes first: sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt-get install python3.13 python3.13-venv python3.13-dev build-essential \
    libcups2-dev libusb-1.0-0 \
    libxcb-cursor0 libxcb-icccm4 libxcb-keysyms1  # required by PySide6's xcb platform plugin

# macOS (Homebrew, local dev)
brew install python@3.13 cups
```

### Python dependencies

```bash
pip install -r requirements.txt          # core + test deps
# or, with extras from pyproject.toml:
pip install -e ".[dev]"
```

Core: `PySide6`, `opencv-contrib-python-headless`, `numpy`, `PyYAML`, `python-dotenv`,
`onnx`, `onnxruntime`, `mediapipe`, `pyserial`, `pyfingerprint`, `requests`,
`python-escpos`, `pyusb`, `Pillow`, and `pycups` (non-Windows).

**Optional backends:**
- `nbis-py` — only needed for NFIQ2 fingerprint quality scoring.

---

## Models

Only the small YuNet detector ships in the repository. The embedder models
are large binaries (well over GitHub's 100MB push limit) and are git-ignored
— fetch/copy them onto the target machine separately.

```
models/
  face_detection_yunet_2026may.onnx    # YuNet face detector             (in repo)
  aurar100.onnx                        # AuraFace 512-d embedder         (git-ignored — add manually, ~261MB)
  face_recognition_sface_2021dec.onnx  # SFace 128-d embedder            (git-ignored — add manually, ~39MB)
motor/models/
  face_detection_yunet_2026may.onnx    # motor-tracker's own YuNet copy  (in repo)
```

Model paths are configurable in `config.yaml`. The old two-stage
YOLOX→Pose→YuNet motor-tracking state machine (and its `scrfd_500m.onnx`,
`pose_landmarker_lite.task`, `yolox_tiny.onnx` models) was replaced by the
`auto_sweep_cycle` sweep + HC-SR04 ultrasonic presence gate — those files are
no longer used and were removed.

---

## Installation

```bash
git clone <repository-url>
cd am-fru-Video-Stream

python3.13 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

cp config.example.yaml config.yaml      # then edit for your setup
cp .env.example .env                     # optional: server creds / overrides
```

Place the model files (see above), then run.

> **Note:** `config.yaml` is git-ignored — it may hold environment-specific paths
> and server URLs.

---

## Usage

```bash
python main.py [OPTIONS]
```

| Option | Description |
|---|---|
| `-c, --config FILE` | Path to a YAML/JSON config file |
| `-o, --output DIR` | Output folder for captured images |
| `-d, --devices ID...` | Camera device IDs to scan (e.g. `0 2 4`) |
| `-m, --max-cameras N` | Max cameras to display (default 3) |
| `-v, --verbose` | Enable debug logging |
| `--log-file FILE` | Write logs to a file |
| `--kiosk` | Full-screen kiosk mode (escape with `Ctrl+Shift+Q`) |

Server vs diagnostic mode is selected in config (`server.enabled`); the app
falls back to diagnostic SQLite if the server can't be reached.

### Examples

```bash
python main.py                        # default config (config.yaml)
python main.py --kiosk                # full-screen kiosk
python main.py -c my_config.yaml -v   # custom config, debug logs
python main.py -d 0 2 -o ./captures   # cameras 0 & 2, custom output
```

### Standalone motor utilities

For bringing up / debugging the rig without the full app:

```bash
# Sweep the rig top→bottom while recording all cameras
python motor_sweep_capture.py --cameras 0 1 2

# Sweep + record, then run recognition on the captured video and print the name
python motor_sweep_recognise.py --recognise-cam 0
```

---

## Configuration

Copy `config.example.yaml` → `config.yaml`. Key sections:

| Section | Purpose |
|---|---|
| `camera` | device IDs, max display, fps, timeouts |
| `capture` | output folder, image format, JPEG quality |
| `display` | window / preview sizes |
| `logging` | level, optional log file |
| `fingerprint` | serial port, baud, countdown, verification threshold |
| `database` | SQLite path (diagnostic mode) |
| `session` | session folder, login requirement, screen timings |
| `printer` | badge printing: `single_printer_mode` toggle, `single_printer`, per-category `categories` map |
| `server` | FRU API host/port/paths and server-mode timing |
| `diagnostic` | offline-mode toggle |
| `face_recognition` | backend(s), thresholds, model paths, save dir |
| `motor_tracker` | rig enable/mock, serial port, soft limits, park position |
| `yunet` / `yolox` / `pose` / `tracker` / `capture_tracker` | detector + two-stage tracker tuning |
| `qr_fallback` | QR scan fallback when recognition fails |
| `health_monitor` | hardware health polling: `enabled` (log + UI warning banner) / `enforce_halt` (stop rig on fault — reserved, not implemented yet), poll interval, debounce, and per-device staleness thresholds |

Sensitive values (server credentials, etc.) can be supplied via `.env`
(see `.env.example`).

---

## Project structure

```
am-fru-Video-Stream/
├── main.py                       # PySide6 Qt kiosk app (entry point)
├── camera.py                     # camera enumeration helpers
├── camera_process.py             # per-camera worker process + proxy (frames, motor, recognition)
├── config.py                     # YAML/JSON + .env configuration
├── database.py                   # SQLite sessions + diagnostic faces (WAL)
├── session.py                    # session lifecycle + file organisation
├── face_recognition.py           # recognition manager (server/diagnostic)
├── face_recognition_pipeline.py  # detect → align → embed → search pipeline
├── scrfd.py                      # SCRFD ONNX wrapper
├── fingerprint.py                # fingerprint sensor manager
├── fingerprint_process.py        # fingerprint worker process + proxy
├── fingerprintquality.py         # NFIQ2 / NBIS quality grading
├── fru_api_client.py             # FRU REST API client (server mode)
├── health_monitor.py             # hardware health polling (motor/cameras/fingerprint/screen)
├── printer.py                    # ESC/POS + CUPS badge / QR printing
├── motor_sweep_capture.py        # standalone: sweep + record
├── motor_sweep_recognise.py      # standalone: sweep + record + recognise
├── motor/                        # Arduino tilt-rig control
│   ├── controller.py             #   serial controller (soft limits, watchdog)
│   ├── mock_controller.py        #   no-hardware fallback
│   ├── motor_factory.py          #   auto-detect Arduino, else mock
│   ├── decision.py, capture.py   #   motor decision + lock-frame capture
│   ├── person_detector.py        #   YOLOX person detector
│   └── scrfd.py
├── detectors/                    # two-stage tracker
│   ├── two_stage_tracker.py
│   ├── factory.py, tracker_config.py
│   ├── yolox_person_backend.py, pose_backend.py
│   ├── scrfd_backend.py, yunet_backend.py
├── utils/validation.py
├── models/  motor/models/        # ONNX / Task model files (not vendored)
├── tests/                        # pytest suite (28 files)
├── config.example.yaml  .env.example
├── requirements.txt  pyproject.toml  pytest.ini
└── README.md
```

---

## Development

### Running tests

The suite mocks all hardware (cameras, motor serial, ONNX/MediaPipe models,
multiprocessing), so it runs with no devices attached.

```bash
pytest                                   # full suite + coverage gate (92%)
pytest -n auto                           # parallel
pytest tests/test_camera_process.py      # a single file
pytest --cov=. --cov-report=html         # HTML coverage report → htmlcov/
```

> If `source .venv/bin/activate` resolves to the wrong interpreter, invoke the
> venv Python directly: `./.venv/bin/python -m pytest`.

### Code coverage

`pytest.ini` enforces a **92%** minimum (`--cov-fail-under=92`); current coverage
is ~92%. The uncovered remainder is hardware/native-bound code that can't be
exercised without devices (model-loading constructors, the multiprocessing child
entry points, serial-only branches).

---

## License

MIT — see `pyproject.toml`.
