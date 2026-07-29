---
type: Concept
title: Badge Printing
description: ESC/POS + CUPS badge printing with QR codes, single- or per-category printer routing.
resource: raw_sources/README.md
tags:
  - printing
  - escpos
  - cups
timestamp: 2026-07-24T00:00:00Z
---

# Summary

Badges print via ESC/POS + CUPS (Linux) or direct-USB (macOS), including QR
codes. Two routing modes are supported.

# Key Concepts

- `printer.py` — ESC/POS + CUPS badge / QR printing
- `single_printer_mode: true` (default shipped config) — every category routes to one printer
- `single_printer_mode: false` — VVIP / VIP / GENERAL / STAFF each print on a dedicated device
- Config keys: `single_printer`, `categories` map (per `printer` config section)

# Related Concepts

- [Architecture](architecture.md)
- [Configuration](../guides/configuration.md)

# References

- README.md § Features, § Configuration
