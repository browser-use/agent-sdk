"""
A framework for building agentic applications with LLMs.

Example:
    from bu_agent_sdk import Agent
    from bu_agent_sdk.llm import ChatOpenAI
    from bu_agent_sdk.tools import tool

    @tool("Add two numbers")
    async def add(a: int, b: int) -> int:
        return a + b

    agent = Agent(
        llm=ChatOpenAI(model="gpt-4o"),
        tools=[add],
    )

    result = await agent.query("What is 2 + 3?")
"""

from bu_agent_sdk.agent import Agent
from bu_agent_sdk.observability import Laminar, observe, observe_debug
from bu_agent_sdk.langfuse_observability import (
    LangfuseClient,
    observe_langfuse,
    observe_langfuse_debug,
    is_langfuse_available,
    flush_langfuse,
)

__all__ = [
    "Agent",
    # Laminar observability
    "Laminar",
    "observe",
    "observe_debug",
    # Langfuse observability
    "LangfuseClient",
    "observe_langfuse",
    "observe_langfuse_debug",
    "is_langfuse_available",
    "flush_langfuse",
]
