from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest
from pyfakefs.fake_filesystem import FakeFilesystem
from pytest import MonkeyPatch

from keyrings.gitlab_pypi import system_config_paths, user_config_path


@pytest.mark.skipif(sys.platform != "linux", reason="requires Linux")
def test_linux_user_config_dir() -> None:
    assert user_config_path() == Path("~/.config").expanduser()


@pytest.mark.skipif(sys.platform != "darwin", reason="requires macOS")
def test_macos_user_config_dir(fs: FakeFilesystem, monkeypatch: MonkeyPatch) -> None:
    # Default is Linux-like ~/.config
    assert user_config_path() == Path("~/.config").expanduser()

    # macOS convention will be used if it exists
    path = Path("~/Library/Application Support/gitlab-pypi").expanduser()
    fs.create_dir(path)
    assert user_config_path() == path

    # XDG_CONFIG_HOME replaces the macOS convention
    monkeypatch.setenv("XDG_CONFIG_HOME", "/foo")
    assert user_config_path() == Path("/foo")


@pytest.mark.skipif(sys.platform != "win32", reason="requires Windows")
def test_windows_user_config_dir() -> None:
    localappdata = os.environ["LOCALAPPDATA"]
    assert user_config_path() == Path(localappdata, "gitlab-pypi")


@pytest.mark.skipif(sys.platform != "linux", reason="requires Linux")
def test_linux_system_config_dir(monkeypatch: MonkeyPatch) -> None:
    assert system_config_paths() == [Path("/etc/xdg/gitlab-pypi"), Path("/etc")]
    monkeypatch.setenv("XDG_CONFIG_DIRS", "/etc/foo:/etc/bar")
    assert system_config_paths() == [
        Path("/etc/bar/gitlab-pypi"),
        Path("/etc/foo/gitlab-pypi"),
        Path("/etc"),
    ]


@pytest.mark.skipif(sys.platform != "darwin", reason="requires macOS")
def test_macos_system_config_dir(monkeypatch: MonkeyPatch) -> None:
    framework = "Frameworks/Python.framework/Versions/3.15"
    monkeypatch.setattr(sys, "base_prefix", f"/Library/{framework}")
    assert system_config_paths() == [Path("/Library/Application Support/gitlab-pypi")]

    # platformdirs adds a directory if Python was installed with Homebrew
    homebrew_prefix = f"/opt/homebrew/opt/python@3.15/{framework}"
    monkeypatch.setattr(sys, "base_prefix", homebrew_prefix)
    assert system_config_paths() == [
        Path("/Library/Application Support/gitlab-pypi"),
        Path("/opt/homebrew/share/gitlab-pypi"),
    ]

    # XDG_CONFIG_DIRS replaces the macOS convention
    monkeypatch.setenv("XDG_CONFIG_DIRS", "/etc/foo:/etc/bar")
    assert system_config_paths() == [
        Path("/etc/bar/gitlab-pypi"),
        Path("/etc/foo/gitlab-pypi"),
    ]


@pytest.mark.skipif(sys.platform != "win32", reason="requires Windows")
def test_windows_system_config_dir() -> None:
    allusersprofile = os.environ["ALLUSERSPROFILE"]
    assert system_config_paths() == [Path(allusersprofile, "gitlab-pypi")]
