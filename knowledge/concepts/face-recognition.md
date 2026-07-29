---
type: Concept
title: Face Recognition
description: FRU's configurable face detection and embedding pipeline, with two interchangeable embedder backends.
resource: raw_sources/README.md
tags:
  - biometrics
  - face-recognition
  - auraface
  - sface
  - onnx
timestamp: 2026-07-24T00:00:00Z
---

# Summary

FRU supports two configurable embedder backends for face recognition. Both
must match whichever backend the server side is configured for. Detection
uses YuNet/SCRFD in both cases, matching the server's own enrolment
pipeline.

# Key Concepts

- `auraface` — ArcFace-style 512-d embeddings (ONNX)
- `sface` — 128-d embeddings via `cv2.FaceRecognizerSF` (native OpenCV)
- Detection: YuNet / SCRFD (`scrfd.py`)
- Per-stage overrides available: `detector_backend`, `embedder_backend`
- Pipeline: `face_recognition_pipeline.py` — detect → align → embed → search
- `face_recognition.py` — recognition manager, dispatches to server or diagnostic store
- QR fallback (`qr_fallback`) scans a booking QR when face recognition can't identify a visitor

# Related Concepts

- [Architecture](architecture.md)
- [Models](models.md)
- [Modes: Server vs Diagnostic](modes.md)

# References

- README.md § Features, § Configuration
