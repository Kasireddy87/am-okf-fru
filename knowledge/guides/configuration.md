---
type: Tutorial
title: Configuration
description: Config sections and how sensitive values are supplied via .env.
resource: raw_sources/README.md
tags:
  - configuration
  - yaml
  - env
timestamp: 2026-07-24T00:00:00Z
---

# Summary

Copy `config.example.yaml` → `config.yaml`. Config is YAML/JSON with
dot-access and `.env` overrides.

# Key Sections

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
| `health_monitor` | hardware health polling: `enabled` (log + UI warning banner) / `enforce_halt` (stop rig on fault — reserved, not implemented yet), poll interval, debounce, per-device staleness thresholds |

Sensitive values (server credentials, etc.) can be supplied via `.env` (see
`.env.example`).

# Related Concepts

- [Badge Printing](../concepts/badge-printing.md)
- [Health Monitor](../concepts/health-monitor.md)
- [Modes: Server vs Diagnostic](../concepts/modes.md)
- [Face Recognition](../concepts/face-recognition.md)

# References

- README.md § Configuration
