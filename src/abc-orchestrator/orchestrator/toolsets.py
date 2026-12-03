"""Every toolset the orchestrator gives its agent: the one place that decides what it can do."""

from pydantic_ai.toolsets import AbstractToolset, FunctionToolset


arithmetic = FunctionToolset[None](id="arithmetic")


@arithmetic.tool_plain
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


TOOLSETS: list[AbstractToolset[None]] = [arithmetic]
