"""Connection settings for a model provider."""

from pydantic import HttpUrl, SecretStr
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    PyprojectTomlConfigSettingsSource,
    SettingsConfigDict,
)


class SynapseOpenAICompatibleProviderSettings(BaseSettings):
    """Where a provider lives and how to authenticate to it.

    The endpoint is ordinary configuration, so it is read from the `[synapse.provider]` table of the
    nearest `pyproject.toml`; the key is a secret, so it is read from `.env`. Both files are
    resolved against the working directory, because a provider knows nothing about the layout of
    the application that composes it.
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
        """Add `pyproject.toml`, below the environment, above the defaults."""
        return (
            init_settings,
            env_settings,
            dotenv_settings,
            PyprojectTomlConfigSettingsSource(settings_cls),
        )
