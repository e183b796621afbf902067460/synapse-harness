"""The ABC orchestrator: Pydantic AI runs the loop, Pax is the terminal in front of it."""

from asyncio import run
from collections.abc import Sequence
from pathlib import Path

from pydantic_ai import Agent
from pydantic_ai.agent.spec import AgentSpec
from pydantic_ai.capabilities import Thinking
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.providers.system_one import SystemOneProvider
from pydantic_ai.toolsets import AbstractToolset, FunctionToolset
from pydantic_ai.usage import UsageLimits
from pydantic_ai_harness import Coder, PydanticAIDocs, SmartSearch
from pydantic_ai_pax import chat
from pydantic_ai_pax.config import PluginSettings, Settings, resolve_settings
from pydantic_ai_pax.config.project_settings import ProjectSettings, load_project_settings
from pydantic_ai_pax.config.settings_store import SettingsStore
from that_depends import BaseContainer, Provide, inject
from that_depends.providers import List, Singleton

from providers_sdk.models.routerai import RouterAIDecisionModel

from orchestrator.settings import SynapseOrchestratorSettings
from orchestrator.toolsets.arithmetic import add, divide, multiply


class AgentIoC(BaseContainer):
    """What `agent` is injected with: the settings, and the toolsets the agent may call."""

    toolsets: List[AbstractToolset[None]] = List(  # https://pydantic.dev/docs/ai/tools-toolsets/toolsets/
        Singleton(FunctionToolset[None], [add, divide, multiply], id="arithmetic"),
    )
    settings: Singleton[SynapseOrchestratorSettings] = Singleton(SynapseOrchestratorSettings)


@inject
def agent(
    toolsets: Sequence[AbstractToolset[None]] = Provide[AgentIoC.toolsets],
    settings: SynapseOrchestratorSettings = Provide[AgentIoC.settings],
) -> Agent:
    """Build the orchestrator agent, with the capabilities it carries into every run."""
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
            Thinking(effort="medium"),  # https://pydantic.dev/docs/ai/capabilities/thinking/
            SmartSearch(model=judge),  # https://pydantic.dev/docs/ai/harness/smart-search/
            Coder(),  # https://pydantic.dev/docs/ai/harness/coder/
        ],
    )


class PaxIoC(BaseContainer):
    """Everything `main` needs to put the agent on Pax's terminal.

    `settings_store` is this checkout's Pax settings database, where the installer keeps it: it holds
    saved preferences and names the `sessions.db` saved beside it, so two checkouts never share
    conversations and the `.pax` inside the checkout stays where the installer put it.
    """

    settings_store: Singleton[SettingsStore] = Singleton(
        SettingsStore, path=Path(__file__).resolve().parent.parent.parent.parent / ".pax" / "config.db"
    )
    project_settings: Singleton[ProjectSettings] = Singleton(
        load_project_settings, workspace=Path.cwd(), store=settings_store.cast
    )
    pax_settings: Singleton[Settings] = Singleton(
        lambda store, project: resolve_settings(
            {"run.code_mode": False, **store.overrides(), **project.overrides, "model": None}, stored=True
        ),
        store=settings_store.cast,
        project=project_settings.cast,
    )


@inject
def main(
    agent: Agent = Provide[Singleton(agent)],  # noqa: B008
    settings_store: SettingsStore = Provide[PaxIoC.settings_store],
    project_settings: ProjectSettings = Provide[PaxIoC.project_settings],
    pax_settings: Settings = Provide[PaxIoC.pax_settings],
) -> None:
    """Run the orchestrator in Pax's terminal, which is what this module does when started.

    `herdr` is the only plugin declared, so it loads as the plugin it is: no plugin of Pax's wraps this
    agent, and `/plugins` offers none of the others to turn on. `coder` stays out on purpose, since
    `AgentIoC` already carries `Coder` and a second copy would add a second set of coding tools.

    Pax's own flags and subcommands belong to `pax`, which this entry point does not run: `/resume` and
    `/model` are available in the session instead, and every conversation is saved beside `settings_store`.
    """
    run(
        chat(
            agent,
            deps=None,
            usage_limits=UsageLimits(request_limit=pax_settings.request_limit),
            settings=pax_settings,
            store=settings_store,
            project=project_settings,
            builtin_plugins=(PluginSettings(id="herdr", factory="pydantic_ai_pax.builtin_plugins.herdr"),),
        )
    )


if __name__ == "__main__":
    main()
