"""A minimal Pax agent: Pydantic AI runs the loop, Pax is the terminal in front of it."""

from asyncio import run

from pydantic_ai import Agent

agent = Agent(instructions='You are a tiny arithmetic agent. Use the `add` tool for every sum.')


@agent.tool_plain
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


async def main() -> None:
    await agent.to_cli()


if __name__ == "__main__":
    run(main())
