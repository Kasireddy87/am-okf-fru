---
type: Concept
title: Fingerprint Capture
description: Isolated fingerprint sensor process with NBIS/NFIQ2 quality grading.
resource: raw_sources/README.md
tags:
  - biometrics
  - fingerprint
  - nfiq2
timestamp: 2026-07-24T00:00:00Z
---

# Summary

The fingerprint sensor is isolated in its own process. Capture quality is
graded via NBIS/NFIQ2.

# Key Concepts

- `fingerprint.py` — fingerprint sensor manager
- `fingerprint_process.py` — fingerprint worker process + proxy
- `fingerprintquality.py` — NFIQ2 / NBIS quality grading (optional `nbis-py` dependency)
- PyFingerprint-compatible sensor over serial (optional hardware)
- Triggered automatically after a face-recognition LOCK, per [Architecture](architecture.md)

# Related Concepts

- [Architecture](architecture.md)
- [Configuration](../guides/configuration.md)

# References

- README.md § Architecture, § Features, § Requirements
