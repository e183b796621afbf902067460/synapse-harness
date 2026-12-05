"""Settings for the installer, read from the `[synapse.base-env]` table of its own `pyproject.toml`."""

from importlib.resources import files
from pathlib import Path
from typing import ClassVar

from pydantic import HttpUrl, field_validator
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    PyprojectTomlConfigSettingsSource,
    SettingsConfigDict,
)

from install.misc import packaged


class InstallSettings(BaseSettings):
    """Where the installer clones the harness, and where it puts the command.

    The values live in `pyproject.toml`, because they describe the release rather than the machine:
    they change when the repository does, not when someone runs the installer. An environment
    variable overrides each one, so a machine can still choose its own paths.
    """

    PACKAGE: ClassVar[Path] = Path(str(files(__package__)))
    """Where this package's own files are, whether installed as a wheel or imported from a checkout."""

    model_config = SettingsConfigDict(
        pyproject_toml_table_header=("synapse", "base-env"),
        extra="forbid",
    )

    repository_url: HttpUrl
    """The repository the installer clones, or pulls into an existing checkout."""

    install_dir: Path
    """Where the checkout lives: created when it does not exist yet."""

    bin_dir: Path
    """Where the `synapse-harness` launcher is written."""

    @field_validator("install_dir", "bin_dir", mode="before")
    @classmethod
    def _expand_home_dir_path(cls, value: str) -> Path:
        """Turn a configured path into an absolute one, so `~` means the same to every reader."""
        return Path(value).expanduser()

    @property
    def script(self) -> Path:
        """The launcher template, which ships inside the package so a wheel install has it too."""
        return packaged(self.PACKAGE, ".sh")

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
            PyprojectTomlConfigSettingsSource(settings_cls, toml_file=packaged(cls.PACKAGE, "pyproject.toml")),
        )
