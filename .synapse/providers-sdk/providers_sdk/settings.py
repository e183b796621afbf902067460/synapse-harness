"""Connection settings for a model provider."""

import inspect
from pathlib import Path

from pydantic import HttpUrl, SecretStr
from pydantic_settings import (
    BaseSettings,
    DotEnvSettingsSource,
    PydanticBaseSettingsSource,
    PyprojectTomlConfigSettingsSource,
    SettingsConfigDict,
)


class SynapseOpenAICompatibleProviderSettings(BaseSettings):
    """Where a provider lives and how to authenticate to it.

    The endpoint is ordinary configuration, read from the `[synapse.provider]` table of a
    `pyproject.toml`; the key is a secret, read from `.env`. Both files are read from the package
    that defines the settings class being instantiated, so they are found whatever the working
    directory is: a workspace under `src/` keeps its own `.env` and `[synapse.provider]`, and the
    class that inherits this one is what decides which workspace that is.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        pyproject_toml_table_header=("synapse", "provider"),
        extra="forbid",
    )

    base_url: HttpUrl
    """The provider's OpenAI-compatible API root."""

    api_key: SecretStr
    """API key for the model's provider, kept out of logs and `repr`."""

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        """Read `pyproject.toml` below the environment, and `.env` beside the defining package."""
        workspace = Path(inspect.getfile(settings_cls)).resolve().parent.parent
        return (
            init_settings,
            env_settings,
            DotEnvSettingsSource(settings_cls, env_file=workspace / ".env", env_file_encoding="utf-8"),
            PyprojectTomlConfigSettingsSource(settings_cls, toml_file=workspace / "pyproject.toml"),
        )
