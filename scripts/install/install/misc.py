"""Helpers the installer shares with any other script that shells out and reports to a person."""

import shutil
from pathlib import Path


class InstallError(Exception):
    """A failure that is the user's to fix, reported without a traceback."""


def require(program: str, message: str) -> None:
    """Fail before anything is written when a program the installer shells out to is missing."""
    if not shutil.which(program):
        raise InstallError(message)


def packaged(package: Path, name: str) -> Path:
    """This package's copy of `name`, falling back to the checkout root above it.

    A wheel ships `pyproject.toml` and `.sh` inside the package; a source checkout keeps both one
    directory up, beside the project file that built the wheel.
    """
    inside = package / name
    return inside if inside.exists() else package.parent / name
