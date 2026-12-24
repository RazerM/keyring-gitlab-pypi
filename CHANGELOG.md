# Change Log

## Unreleased

### Added

- Python 3.15 support.
- Support for `XDG_CONFIG_HOME` and `XDG_CONFIG_DIRS` on macOS.

### Removed

- Python 3.9 support.
- Python 3.10 support.

### Fixed

- Configuration files in `Library/Application Support` on macOS were ignored if
  `XDG_CONFIG_HOME` or `XDG_CONFIG_DIRS` was set and platformdirs 4.6.0 or later
  was installed.

## 1.2 - 2026-02-27

### Added

- Support deploy tokens by allowing username to be configured.
- Support configuration via environment variables.

## 1.1 - 2025-05-13

### Added

- Support for system-level configuration files.

## 1.0 - 2025-04-22

### Changed

- Configuration file locations were changed to be more idiomatic on all major platforms.

### Fixed

- Origin comparison of configured GitLab URLs was not checking the port.

## 0.3 - 2025-04-17

### Added

- Zero configuration GitLab CI support

## 0.2 - 2025-04-16

### Fixed

- Token was only being returned for index URLs, causing file URLs to fail
  authentication.

## 0.1 - 2025-04-16

Initial release
