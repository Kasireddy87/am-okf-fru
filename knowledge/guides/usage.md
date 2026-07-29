---
type: Tutorial
title: Usage
description: Command-line options and examples for running the FRU kiosk, plus standalone motor utilities.
resource: raw_sources/README.md
tags:
  - usage
  - cli
timestamp: 2026-07-24T00:00:00Z
---

# Summary

```bash
python main.py [OPTIONS]
```

# CLI Options

| Option | Description |
|---|---|
| `-c, --config FILE` | Path to a YAML/JSON config file |
| `-o, --output DIR` | Output folder for captured images |
| `-d, --devices ID...` | Camera device IDs to scan (e.g. `0 2 4`) |
| `-m, --max-cameras N` | Max cameras to display (default 3) |
| `-v, --verbose` | Enable debug logging |
| `--log-file FILE` | Write logs to a file |
| `--kiosk` | Full-screen kiosk mode (escape with `Ctrl+Shift+Q`) |

Server vs diagnostic mode is selected in config (`server.enabled`); the app
falls back to diagnostic SQLite if the server can't be reached — see
[Modes](../concepts/modes.md).

# Examples

```bash
python main.py                        # default config (config.yaml)
python main.py --kiosk                # full-screen kiosk
python main.py -c my_config.yaml -v   # custom config, debug logs
python main.py -d 0 2 -o ./captures   # cameras 0 & 2, custom output
```

# Standalone Motor Utilities

For bringing up / debugging the rig without the full app:

```bash
# Sweep the rig top→bottom while recording all cameras
python motor_sweep_capture.py --cameras 0 1 2

# Sweep + record, then run recognition on the captured video and print the name
python motor_sweep_recognise.py --recognise-cam 0
```

# Related Concepts

- [Motor Tracking](../concepts/motor-tracking.md)
- [Modes: Server vs Diagnostic](../concepts/modes.md)
- [Configuration](configuration.md)

# References

- README.md § Usage
