"""Settings for the installer, read from the `[synapse.base-env]` table of its own `pyproject.toml`."""

from pathlib import Path
from typing import ClassVar

from pydantic import HttpUrl, field_validator
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    PyprojectTomlConfigSettingsSource,
    SettingsConfigDict,
)


class InstallSettings(BaseSettings):
    """Where the installer clones the harness, and where it puts the command.

    The values live in `pyproject.toml` beside the `install` package, because they describe the
    release rather than the machine: they change when the repository does, not when someone runs
    the installer. An environment variable overrides each one, so a machine can still choose its
    own paths.
    """

    ROOT: ClassVar[Path] = Path(__file__).resolve().parent.parent
    """This installer's directory, absolute, so its own files are found whatever the working directory is."""

    model_config = SettingsConfigDict(
        pyproject_toml_table_header=("synapse", "base-env"),
        extra="forbid",
    )

    repository_url: HttpUrl
    """The repository the installer clones, or pulls into an existing checkout."""

    install_dir: Path
    """Where the checkout lives: an existing directory, never created on the checkout's behalf."""

    bin_dir: Path
    """Where the `synapse-harness` launcher is written."""

    @field_validator("install_dir", "bin_dir", mode="before")
    @classmethod
    def _expand_home_dir_path(cls, value: str) -> Path:
        """Turn a configured path into an absolute one, so `~` means the same to every reader."""
        return Path(value).expanduser()

    @property
    def script(self) -> Path:
        """The launcher written into `bin_dir`, beside the `install` package this module belongs to."""
        return self.ROOT / ".sh"

    @property
    def launcher(self) -> Path:
        """The generated `synapse-harness` command."""
        return self.bin_dir / "synapse-harness"

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        """Read `pyproject.toml` below the environment, so an exported variable still wins."""
        return (
            init_settings,
            env_settings,
            PyprojectTomlConfigSettingsSource(settings_cls, toml_file=cls.ROOT / "pyproject.toml"),
        )
