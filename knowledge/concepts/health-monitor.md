---
type: Concept
title: Hardware Health Monitoring
description: Polling-based health monitor for motor, cameras, fingerprint sensor, and display, with a warn-only UI banner.
resource: raw_sources/README.md
tags:
  - health-monitor
  - reliability
  - ui
timestamp: 2026-07-24T00:00:00Z
---

# Summary

`health_monitor.py` polls the motor rig (motor + ESP32/serial link), each
camera, the fingerprint sensor, and the display once a second, reporting
any device going DOWN or RECOVERED.

# Key Concepts

- When `enabled`, a fault is logged and raised as a red banner across the top of the UI naming what failed (e.g. "Camera 2 not responding"), visible on every page
- Detection is debounced — a single dropped poll won't flap the banner
- Recovery is soft — the banner clears once every device reads healthy again
- A display fault is logged, though a banner naturally can't help there
- **Off by default** (`enabled: false`)
- **Warn-only today**: a fault does not stop the machine
- `enforce_halt` — reserved config flag to halt the rig on fault; currently read and logged but **not yet implemented**

# Related Concepts

- [Architecture](architecture.md)
- [Configuration](../guides/configuration.md)

# References

- README.md § Features, § Configuration
