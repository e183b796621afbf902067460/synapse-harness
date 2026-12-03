"""Settings for the ABC orchestrator, read from its agent definition and the provider SDK."""

from pathlib import Path

from providers_sdk.settings import SynapseOpenAICompatibleProviderSettings


class SynapseOrchestratorSettings(SynapseOpenAICompatibleProviderSettings):
    """Connection settings for the orchestrator agent, from this workspace's own `.env` and `[synapse.provider]`."""

    @property
    def abc_orchestrator(self) -> Path:
        """This agent's specification, which `Agent.from_file` reads."""
        return Path(__file__).resolve().parent.parent.parent.parent / "agents" / "abc-orchestrator.yaml"
