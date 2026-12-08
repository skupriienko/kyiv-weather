# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-12-08

### Fixed
- Replaced `pytz` with Python 3.11+ stdlib `zoneinfo.ZoneInfo("Europe/Kyiv")`.
- Guarded CLI execution under `if __name__ == "__main__":` so importing the module does not trigger live network requests.
- Fixed `create_csv()` referencing an undefined global `time_now`.

### Added
- Deterministic offline unit tests in `tests/test_kyiv_weather.py`.
- Runnable offline example in `examples/quickstart.py`.
- `docs/spec.md`, `CHANGELOG.md`, and updated `README.md`.
