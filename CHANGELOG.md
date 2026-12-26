# Change Log

<!-- towncrier release notes start -->

## [1.3](https://github.com/RazerM/keyring-gitlab-pypi/releases/tag/1.3) - 2026-12-26

### Added

- Python 3.15 support. ([#9](https://github.com/RazerM/keyring-gitlab-pypi/issues/9))

### Changed

- On macOS, `XDG_CONFIG_HOME` and `XDG_CONFIG_DIRS` now replace the user and system `Library/Application Support` directories if they are set. ([#14](https://github.com/RazerM/keyring-gitlab-pypi/issues/14))
- On macOS, system configuration files are also read from Homebrew's `share` directory if Python was installed with Homebrew. ([#14](https://github.com/RazerM/keyring-gitlab-pypi/issues/14))

### Removed

- Python 3.9 support. ([#8](https://github.com/RazerM/keyring-gitlab-pypi/issues/8))
- Python 3.10 support. ([#11](https://github.com/RazerM/keyring-gitlab-pypi/issues/11))

### Fixed

- If more than one directory in `XDG_CONFIG_DIRS` has a token for the same GitLab instance, the first one is now used instead of the last. ([#17](https://github.com/RazerM/keyring-gitlab-pypi/issues/17))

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
