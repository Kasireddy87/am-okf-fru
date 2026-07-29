---
type: Concept
title: Project Structure
description: File and directory layout of the am-fru-Video-Stream repository.
resource: raw_sources/README.md
tags:
  - project-structure
  - codebase
timestamp: 2026-07-24T00:00:00Z
---

# Summary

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

# Related Concepts

- [Architecture](../concepts/architecture.md)
- [Development](development.md)

# References

- README.md § Project structure
