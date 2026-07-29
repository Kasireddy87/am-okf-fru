---
type: Concept
title: Models
description: ONNX model files used for face detection and embedding, and which ones ship in the repo vs. must be added manually.
resource: raw_sources/README.md
tags:
  - models
  - onnx
  - yunet
  - auraface
  - sface
timestamp: 2026-07-24T00:00:00Z
---

# Summary

Only the small YuNet detector ships in the repository. The embedder models
are large binaries (over GitHub's 100MB push limit) and are git-ignored —
they must be fetched/copied onto the target machine separately.

# Key Concepts

| File | Purpose | Status |
|---|---|---|
| `models/face_detection_yunet_2026may.onnx` | YuNet face detector | In repo |
| `models/aurar100.onnx` | AuraFace 512-d embedder (~261MB) | Git-ignored — add manually |
| `models/face_recognition_sface_2021dec.onnx` | SFace 128-d embedder (~39MB) | Git-ignored — add manually |
| `motor/models/face_detection_yunet_2026may.onnx` | Motor-tracker's own YuNet copy | In repo |

Model paths are configurable in `config.yaml`.

# Note on Removed Models

`scrfd_500m.onnx`, `pose_landmarker_lite.task`, and `yolox_tiny.onnx` were
used by the old two-stage motor-tracking state machine and are no longer
used — see [Motor Tracking](motor-tracking.md).

# Related Concepts

- [Face Recognition](face-recognition.md)
- [Motor Tracking](motor-tracking.md)
- [Installation](../guides/installation.md)

# References

- README.md § Models
