from collections.abc import Iterator
from contextlib import contextmanager

import nox

nox.needs_version = ">=2026.4.10"

PYPROJECT = nox.project.load_toml("pyproject.toml")
PYTHON_VERSIONS = nox.project.python_versions(PYPROJECT)

nox.options.reuse_existing_virtualenvs = True
nox.options.default_venv_backend = "uv"


@nox.session(python=PYTHON_VERSIONS)
def tests(session: nox.Session) -> None:
    session.run_install(
        "uv",
        "sync",
        "--no-dev",
        "--group=coverage",
        "--group=test",
    )

    session.run(
        "coverage",
        "run",
        "-m",
        "pytest",
        "--numprocesses=auto",
        *session.posargs,
    )


@nox.session(name="test-min-deps", python=PYTHON_VERSIONS)
def test_min_deps(session: nox.Session) -> None:
    with restore_file("uv.lock"):
        session.run_install(
            "uv",
            "sync",
            "--no-dev",
            "--group=test",
            "--resolution=lowest-direct",
        )

        session.run("pytest", "--numprocesses=auto", *session.posargs)


@nox.session(name="test-latest", python=PYTHON_VERSIONS)
def test_latest(session: nox.Session) -> None:
    session.run_install(
        "uv",
        "sync",
        "--no-dev",
        "--group=test",
        "--no-install-project",
    )
    session.run_install("uv", "pip", "install", "--upgrade", ".")

    session.run("pytest", "--numprocesses=auto", *session.posargs)


@nox.session(python=PYTHON_VERSIONS)
def typing(session: nox.Session) -> None:
    session.run_install(
        "uv",
        "sync",
        "--no-dev",
        "--group=test",
        "--group=typing",
    )
    session.run(
        "mypy",
        "src/keyrings",
        "tests",
        # This environment variable is required in combination with
        # explicit_package_bases in pyproject.toml so that namespace packages work.
        env={"MYPYPATH": "src"},
    )


@contextmanager
def restore_file(path: str) -> Iterator[None]:
    with open(path, "rb") as f:
        original = f.read()
    try:
        yield
    finally:
        with open(path, "wb") as f:
            f.write(original)
