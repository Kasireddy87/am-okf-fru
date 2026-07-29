---
type: Tutorial
title: Development
description: Running the test suite and coverage requirements for FRU.
resource: raw_sources/README.md
tags:
  - development
  - testing
  - pytest
  - coverage
timestamp: 2026-07-24T00:00:00Z
---

# Summary

The test suite mocks all hardware (cameras, motor serial, ONNX/MediaPipe
models, multiprocessing), so it runs with no devices attached.

# Running Tests

```bash
pytest                                   # full suite + coverage gate (92%)
pytest -n auto                           # parallel
pytest tests/test_camera_process.py      # a single file
pytest --cov=. --cov-report=html         # HTML coverage report → htmlcov/
```

If `source .venv/bin/activate` resolves to the wrong interpreter, invoke the
venv Python directly: `./.venv/bin/python -m pytest`.

# Code Coverage

`pytest.ini` enforces a **92%** minimum (`--cov-fail-under=92`); current
coverage is ~92%. The uncovered remainder is hardware/native-bound code
that can't be exercised without devices (model-loading constructors, the
multiprocessing child entry points, serial-only branches).

# Related Concepts

- [Project Structure](project-structure.md)
- [Architecture](../concepts/architecture.md)

# References

- README.md § Development
