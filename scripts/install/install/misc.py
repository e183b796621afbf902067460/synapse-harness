"""Helpers the installer shares with any other script that shells out and reports to a person."""

import shutil


class InstallError(Exception):
    """A failure that is the user's to fix, reported without a traceback."""


def require(program: str, message: str) -> None:
    """Fail before anything is written when a program the installer shells out to is missing."""
    if not shutil.which(program):
        raise InstallError(message)
