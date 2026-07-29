---
type: Concept
title: Requirements
description: Hardware and software prerequisites for running FRU.
resource: raw_sources/README.md
tags:
  - requirements
  - hardware
  - dependencies
timestamp: 2026-07-24T00:00:00Z
---

# Summary

- Python 3.13 on Ubuntu 24.04 LTS (target baseline); Python 3.13 on macOS also works for local dev
- A webcam (V4L2 on Linux, AVFoundation on macOS)
- *(optional)* Arduino tilt-rig over USB serial — without it, a mock motor is used
- *(optional)* PyFingerprint-compatible fingerprint sensor over serial
- *(optional)* CUPS-managed printer for badges

# Related Concepts

- [Installation](../guides/installation.md)
- [Motor Tracking](motor-tracking.md)
- [Fingerprint Capture](fingerprint-capture.md)
- [Badge Printing](badge-printing.md)

# References

- README.md § Requirements
