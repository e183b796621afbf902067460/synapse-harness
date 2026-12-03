"""Settings for the ABC orchestrator, read from its agent definition and the provider SDK."""

from pathlib import Path
from typing import ClassVar

from pydantic import Field
from pydantic_settings import BaseSettings

from providers_sdk.settings import SynapseOpenAICompatibleProviderSettings


class SynapseOrchestratorSettings(BaseSettings):
    """Connection settings for the orchestrator agent.

    The provider owns where its endpoint and key come from, so this class adds no environment
    plumbing of its own: it only knows that an orchestrator talks to one provider. Where the
    agent lives, what it is told to do and which model it uses are not settings either; they are
    the agent specification in `agents/<agent>.yaml`.
    """

    _root: ClassVar[Path] = Path(__file__).resolve().parent.parent
    """The `abc-orchestrator` directory: absolute, so no source depends on the working directory."""

    provider: SynapseOpenAICompatibleProviderSettings = Field(default_factory=SynapseOpenAICompatibleProviderSettings)
    """Where the provider lives and how to authenticate to it, resolved by the provider itself."""

    @property
    def agents(self) -> Path:
        """The workspace's `agents` directory, holding one specification per agent."""
        return self._root.parent.parent / "agents"

    @property
    def abc_orchestrator(self) -> Path:
        """This agent's specification, which `Agent.from_file` reads."""
        return self.agents / "abc-orchestrator.yaml"
