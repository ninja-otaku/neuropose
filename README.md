# neuropose

Human pose to robot motion policy bridge — imitation learning from webcam demos

## Status

**Scaffold ready for contributors.**

Implementation requires MediaPipe + ROS2 for full operation. The repository provides:

- Abstract base classes and dataclass models
- Stub implementations with `NotImplementedError` and clear docstrings
- CI pipeline (lint + smoke tests)
- Project structure ready for contribution

## Install

```bash
pip install -e ".[dev]"
```

## Contributing

1. Fork the repo
2. Set up MediaPipe + ROS2
3. Implement the stubs in `src/neuropose/`
4. Add tests in `tests/`
5. Open a PR

## License

MIT
