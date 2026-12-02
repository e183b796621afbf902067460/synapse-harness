"""Settings for the ABC orchestrator, read from its own `pyproject.toml` and `.env`."""

from pathlib import Path
from typing import ClassVar

from pydantic import SecretStr
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    PyprojectTomlConfigSettingsSource,
    SettingsConfigDict,
)

from providers_sdk.settings import SynapseOpenAICompatibleProviderSettings


class SynapseOrchestratorSettings(BaseSettings):
    """Configuration for the orchestrator agent.

    Values come from the `[synapse.orchestrator]` table of `abc-orchestrator/pyproject.toml`
    and from `abc-orchestrator/.env`, whichever directory `pax` was started in.
    """

    _root: ClassVar[Path] = Path(__file__).resolve().parent.parent
    """The `abc-orchestrator` directory: absolute, so neither file depends on the working directory."""

    model_config = SettingsConfigDict(
        env_file=_root / ".env",
        env_file_encoding="utf-8",
        env_prefix="SYNAPSE_ORCHESTRATOR_",
        pyproject_toml_table_header=("synapse", "orchestrator"),
        extra="forbid",
    )

    model_name: str | None = None
    """Provider-qualified model name; `None` leaves the choice to Pax."""

    instructions: str = "You are the ABC orchestrator."
    """Extra instructions for the agent's system prompt."""

    api_key: SecretStr | None = None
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
        """Add `pyproject.toml`, below the environment, above the defaults.

        The source is built with an absolute path so it reads this package's file, not whichever
        `pyproject.toml` happens to sit above the working directory.
        """
        return (
            init_settings,
            env_settings,
            dotenv_settings,
            PyprojectTomlConfigSettingsSource(settings_cls, cls._root / "pyproject.toml"),
        )
