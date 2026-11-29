# DOF Calculator

Calculate hyperfocal distance, near focus limit, far focus limit and depth of field from focal length, aperture, focus distance and circle of confusion.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/preview.svg" alt="DOF Calculator animated workflow illustration" width="100%">

## Features

- Computes hyperfocal distance and near/far focus limits.
- Accepts focal length, f-number, focus distance and circle of confusion in millimetres.
- Reports infinity when the far focus limit reaches beyond the hyperfocal boundary.
- Keeps sensor-format presets out of the math so the circle of confusion is explicit.
- Includes numeric edge-case tests.

## Quick start

Python 3.10 or newer is required. There are no third-party runtime dependencies.

```bash
python3 main.py 50 2.8 3000 0.029
python3 -m unittest discover -s tests -v
```

## Example

```text
Hyperfocal: 30.8 m
Near limit: 2.73 m
Far limit: 3.33 m
Depth of field: 0.60 m
```

## Notes

The result is a conventional thin-lens approximation. Actual perceived sharpness also depends on output size, viewing distance, lens behaviour and focus accuracy.

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — automated tests
- `assets/preview.svg` — animated README illustration

## Contributing

Keep the command-line interface predictable, add regression tests for edge cases, and document any change to the output format.

## License

MIT. See [LICENSE](LICENSE).
