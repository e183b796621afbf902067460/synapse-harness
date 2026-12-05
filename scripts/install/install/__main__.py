"""Install `synapse-harness`: clone the harness, then write the launcher that runs it.

Everything the installer creates is listed here: the checkout, `.pax` inside it, and one launcher
script. It never starts Pax itself, so it stays usable when its own stdin is a pipe, as it is under
`curl … | uv run -`.
"""

import shlex
from pathlib import Path

from bash import bash
from loguru import logger
from pydantic import HttpUrl
from that_depends import BaseContainer, Provide
from that_depends.providers import Singleton

from install.misc import InstallError, require
from install.settings import InstallSettings


class IoC(BaseContainer):
    """What `main` is injected with: the values describing this install."""

    settings: Singleton[InstallSettings] = Singleton(InstallSettings)


def _pull(to: Path) -> None:
    logger.info(f"Pulling {to}...")
    bash(f"git -C {shlex.quote(to.as_posix())} pull --ff-only")


def _clone(from_: HttpUrl, to: Path) -> None:
    logger.info(f"Cloning {from_} into {to}...")
    bash(f"git clone --depth 1 {shlex.quote(from_.unicode_string())} {shlex.quote(to.as_posix())}")


def _is_checkout(path: Path) -> bool:
    """Whether `path` is the root of a Git checkout, which is what `git -C path pull` needs.

    Asking Git is the only test that holds: a worktree or submodule keeps `.git` as a file, so a
    directory check misses it, and a directory nested inside another checkout answers "inside work
    tree" too, so the root Git reports has to be this path rather than an ancestor.
    """
    toplevel = bash(f"git -C {shlex.quote(path.as_posix())} rev-parse --show-toplevel")
    return toplevel.code == 0 and Path(toplevel.value()).resolve() == path.resolve()


def install(settings: InstallSettings) -> None:
    """Clone the harness, or fast-forward the checkout that is already there."""
    if not settings.install_dir.is_dir():
        raise InstallError(f"{settings.install_dir} does not exist; create it first!")
    [
        _pull(to=settings.install_dir)
        if _is_checkout(settings.install_dir)
        else _clone(from_=settings.repository_url, to=settings.install_dir)
    ]


@IoC.inject
def main(settings: InstallSettings = Provide[IoC.settings]) -> None:
    """Clone or update the checkout, then publish the launcher that runs it."""
    install(settings)

    (settings.install_dir / ".pax").mkdir(exist_ok=True)
    settings.bin_dir.mkdir(parents=True, exist_ok=True)

    script = settings.script.read_text(encoding="utf-8").replace("@INSTALL_DIR@", settings.install_dir.as_posix())
    settings.launcher.write_text(script, encoding="utf-8")
    settings.launcher.chmod(0o755)
    logger.info("Installed: synapse-harness!")


if __name__ == "__main__":
    require("git", "git is required: https://git-scm.com/downloads")
    require("uv", "uv is required: https://docs.astral.sh/uv/getting-started/installation/")
    main()
