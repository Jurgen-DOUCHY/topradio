# Changelog

All notable changes to this project will be documented in this file.

## [1.1.0] - 2026-12-27

### Added
- feat(topradio): add __init__.py – basic setup
- feat(topradio): add config_flow.py – configuration flow
- feat(topradio): add const.py – station definitions and constants
- feat(topradio): add coordinator.py – core coordination logic
- feat(topradio): add sensor.py – now playing detection
- feat(topradio): add services.py / services.yaml – service integrations
- feat(topradio): add media_source.py – stream sources
- chore: move integration files into custom_components/topradio/
- chore: bump version to 1.1.0
- docs: add CHANGELOG.md
- docs: update README.md

### Changed
- chore: update README.md with installation instructions and badges
- docs: update CHANGELOG.md format

### Fixed
- chore: remove duplicate root-level files to avoid conflicts
- chore: ensure all files reside in custom_components/topradio/ directory

## [1.0.3] - 2026-12-27

### Added
- Initial release of TOPradio integration