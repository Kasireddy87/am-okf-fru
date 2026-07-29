---
type: Concept
title: "Modes: Server vs Diagnostic"
description: FRU's two operating modes for identification and enrolment.
resource: raw_sources/README.md
tags:
  - modes
  - server
  - diagnostic
  - fallback
timestamp: 2026-07-24T00:00:00Z
---

# Summary

FRU runs in one of two modes for identification and enrolment.

# Key Concepts

- **Server mode** — identification/enrolment go through the FRU REST API (`fru_api_client.py`)
- **Diagnostic mode** — fully offline, using a local SQLite face/session store (`database.py`)
- Automatic fallback to diagnostic mode when the server is unreachable
- Mode is selected via config (`server.enabled`)

# Related Concepts

- [Architecture](architecture.md)
- [Face Recognition](face-recognition.md)
- [Configuration](../guides/configuration.md)

# References

- README.md § Architecture, § Usage
