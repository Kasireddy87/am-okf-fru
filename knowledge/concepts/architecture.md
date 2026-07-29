---
type: Concept
title: Architecture
description: Multi-process design of the FRU kiosk — Qt UI plus isolated camera and fingerprint worker processes.
resource: raw_sources/README.md
tags:
  - architecture
  - multiprocessing
  - qt
timestamp: 2026-07-24T00:00:00Z
---

# Summary

FRU is multi-process by design. The Qt UI runs in the main process
(`main.py`). Each camera and the fingerprint sensor run in their own OS
process, communicating with the main process over `multiprocessing.Pipe`
for commands and a shared-memory ring buffer for frames. This isolation
keeps USB access, native ML libraries, and the Qt event loop from
contending with each other.

# Key Concepts

- Main process: `main.py` (PySide6 Qt UI), owns the kiosk session flow and screens
- `camera_process.py` — `CameraWorker`, one per camera: ring-buffer frames, face recognition, motor + tracker control
- `fingerprint_process.py` — `FingerprintWorker`: ZFM/PyFingerprint sensor, NFIQ2 quality gate
- Motor rig (Arduino tilt rig) driven from the camera worker
- HC-SR04 ultrasonic presence gate, with YuNet as a fallback face-in-frame check
- `face_recognition_pipeline.py` sends embeddings to the server API or local SQLite

# Behavior

The face camera worker drives the motor via `auto_sweep_cycle`, sweeping the
rig top→bottom on a timer while the ultrasonic sensor gates presence. On
**LOCK** it auto-fires a 3-image capture, parks the rig, then triggers
fingerprint capture and badge printing.

# Related Concepts

- [Motor Tracking](motor-tracking.md)
- [Face Recognition](face-recognition.md)
- [Fingerprint Capture](fingerprint-capture.md)
- [Modes: Server vs Diagnostic](modes.md)

# References

- README.md § Architecture
