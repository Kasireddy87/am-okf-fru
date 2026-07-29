---
type: Concept
title: Motor Tracking
description: Arduino NEMA23 ball-screw tilt rig that physically points the camera at a visitor's face.
resource: raw_sources/README.md
tags:
  - motor
  - arduino
  - hardware
  - tracking
timestamp: 2026-07-24T00:00:00Z
---

# Summary

An Arduino NEMA23 ball-screw tilt rig (`motor/`) physically tracks a
visitor's face. It has a soft-limit corridor, auto-return-to-park,
a watchdog, and a mock controller fallback when no hardware is present.

# Key Concepts

- `auto_sweep_cycle` sweeps the rig top→bottom on a timer
- Presence is gated by an HC-SR04 ultrasonic sensor
- YuNet is only a fallback face-in-frame check when the sensor is stale or disabled — no neural-net person detector runs in the live loop
- `motor/controller.py` — serial controller with soft limits and watchdog
- `motor/mock_controller.py` — no-hardware fallback
- `motor/motor_factory.py` — auto-detects the Arduino, else uses the mock
- Standalone utilities: `motor_sweep_capture.py`, `motor_sweep_recognise.py`

# Note on Legacy Design

An older two-stage YOLOX→Pose→YuNet motor-tracking state machine (and its
`scrfd_500m.onnx`, `pose_landmarker_lite.task`, `yolox_tiny.onnx` models)
was replaced by the current `auto_sweep_cycle` + HC-SR04 gate approach.
Those model files are no longer used and were removed.

# Related Concepts

- [Architecture](architecture.md)
- [Face Recognition](face-recognition.md)
- [Models](models.md)

# References

- README.md § Architecture, § Features, § Models
