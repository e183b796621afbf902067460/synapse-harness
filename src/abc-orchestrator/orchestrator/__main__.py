"""The ABC orchestrator: Pydantic AI runs the loop, Pax is the terminal in front of it."""

from asyncio import run
from collections.abc import Sequence

from pydantic_ai import Agent
from pydantic_ai.agent import AgentSpec
from pydantic_ai.capabilities import Thinking
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.providers.system_one import SystemOneProvider
from pydantic_ai.toolsets import AbstractToolset, FunctionToolset
from pydantic_ai_harness import Coder, PydanticAIDocs, SmartSearch, Permissions
from that_depends import BaseContainer, Provide
from that_depends.providers import List, Singleton

from providers_sdk.models.routerai import RouterAIDecisionModel

from orchestrator.settings import SynapseOrchestratorSettings
from orchestrator.toolsets.arithmetic import add, divide, multiply


class IoC(BaseContainer):
    """What `main` is injected with: the settings, and the toolsets the agent may call."""

    toolsets: List[AbstractToolset[None]] = List(  # https://pydantic.dev/docs/ai/tools-toolsets/toolsets/
        Singleton(FunctionToolset[None], [add, divide, multiply], id="arithmetic"),
    )
    settings: Singleton[SynapseOrchestratorSettings] = Singleton(SynapseOrchestratorSettings)


@IoC.inject
def main(
    toolsets: Sequence[AbstractToolset[None]] = Provide[IoC.toolsets],
    settings: SynapseOrchestratorSettings = Provide[IoC.settings],
) -> Agent:
    """Build the orchestrator agent that `python -m orchestrator` and Pax both run."""
    provider = OpenAIProvider(
        base_url=settings.base_url.unicode_string(),
        api_key=settings.api_key.get_secret_value(),
    )
    judge: RouterAIDecisionModel = RouterAIDecisionModel(
        model_name="perplexity/pplx-decider-v1.2",
        provider=SystemOneProvider(
            base_url=settings.base_url.unicode_string(),
            api_key=settings.api_key.get_secret_value(),
        ),
    )
    spec = AgentSpec.from_file(settings.abc_orchestrator)
    return Agent.from_spec(
        spec=spec,
        model=OpenAIChatModel(
            model_name=spec.model,  # pyrefly: ignore[bad-argument-type]
            provider=provider,
        ),
        toolsets=toolsets,
        capabilities=[
            PydanticAIDocs(),
            Thinking(effort="medium"),
            SmartSearch(model=judge),  # https://pydantic.dev/docs/ai/harness/smart-search/
            Coder(),
        ],
    )


agent: Agent = main()


if __name__ == "__main__":
    run(agent.to_cli())
