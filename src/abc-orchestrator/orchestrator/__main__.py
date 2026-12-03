"""The ABC orchestrator: Pydantic AI runs the loop, Pax is the terminal in front of it."""

from asyncio import run

from pydantic_ai import Agent
from pydantic_ai.agent import AgentSpec
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from that_depends import BaseContainer, Provide
from that_depends.providers import Factory

from orchestrator.settings import SynapseOrchestratorSettings
from orchestrator.toolsets import TOOLSETS


class IoC(BaseContainer):
    """The settings `main` is injected with."""

    settings: Factory[SynapseOrchestratorSettings] = Factory(SynapseOrchestratorSettings)


@IoC.inject
async def main(settings: SynapseOrchestratorSettings = Provide[IoC.settings]) -> None:
    """Run the orchestrator against the terminal."""
    provider = OpenAIProvider(
        base_url=str(settings.provider.base_url),
        api_key=settings.provider.api_key.get_secret_value(),
    )
    spec = AgentSpec.from_file(settings.abc_orchestrator)
    agent = Agent.from_spec(spec, model=OpenAIChatModel(spec.model, provider=provider), toolsets=TOOLSETS)  # fmt: skip  # pyrefly: ignore[bad-argument-type]
    await agent.to_cli()


if __name__ == "__main__":
    run(main())
