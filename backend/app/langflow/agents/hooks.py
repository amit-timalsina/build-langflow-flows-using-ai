"""
Agent Hooks for Observability and Lifecycle Tracking.

Provides custom hooks for monitoring agent execution:
- Agent start/end events
- Tool call tracking
- Handoff monitoring
- Langfuse integration for cost tracking
- Usage statistics

Based on OpenAI Agents SDK hooks patterns from examples.
"""

from typing import Any, Optional

from agents import Agent, AgentHooks, RunContextWrapper, RunHooks, Tool, Usage
from agents.items import ModelResponse, TResponseInputItem
from langfuse import get_client


class LangflowAgentHooks(AgentHooks[Any]):
    """
    Agent-level hooks for individual agent lifecycle tracking.

    Each agent can have its own hooks instance for custom behavior.
    """

    def __init__(self, display_name: str):
        """
        Initialize agent hooks.

        Args:
            display_name: Human-readable name for logging
        """
        self.display_name = display_name
        self.event_counter = 0

    async def on_start(self, context: RunContextWrapper[Any], agent: Agent[Any]) -> None:
        """Called when agent starts execution."""
        self.event_counter += 1
        print(f"### [{self.display_name}] Event {self.event_counter}: Agent started")

    async def on_end(self, context: RunContextWrapper[Any], agent: Agent[Any], output: Any) -> None:
        """Called when agent completes execution."""
        self.event_counter += 1
        output_preview = str(output)[:100] if output else "None"
        print(
            f"### [{self.display_name}] Event {self.event_counter}: Agent ended with output: {output_preview}..."
        )

    async def on_handoff(
        self, context: RunContextWrapper[Any], agent: Agent[Any], source: Agent[Any]
    ) -> None:
        """Called when control is handed off between agents."""
        self.event_counter += 1
        print(
            f"### [{self.display_name}] Event {self.event_counter}: "
            f"Handoff from {source.name} to {agent.name}"
        )

    async def on_tool_start(
        self, context: RunContextWrapper[Any], agent: Agent[Any], tool: Tool
    ) -> None:
        """Called when agent starts using a tool."""
        self.event_counter += 1
        print(f"### [{self.display_name}] Event {self.event_counter}: Tool {tool.name} started")

    async def on_tool_end(
        self, context: RunContextWrapper[Any], agent: Agent[Any], tool: Tool, result: str
    ) -> None:
        """Called when tool execution completes."""
        self.event_counter += 1
        result_preview = result[:100] if result else "None"
        print(
            f"### [{self.display_name}] Event {self.event_counter}: "
            f"Tool {tool.name} ended with result: {result_preview}..."
        )


class LangflowRunHooks(RunHooks):
    """
    Run-level hooks for tracking entire workflow execution.

    These hooks track usage across all agents in the run.
    """

    def __init__(self, enable_langfuse: bool = True):
        """
        Initialize run hooks.

        Args:
            enable_langfuse: Whether to send traces to Langfuse
        """
        self.event_counter = 0
        self.enable_langfuse = enable_langfuse
        self.langfuse_client = get_client() if enable_langfuse else None

    def _usage_to_str(self, usage: Usage) -> str:
        """Format usage statistics as string."""
        return (
            f"{usage.requests} requests, {usage.input_tokens} input tokens, "
            f"{usage.output_tokens} output tokens, {usage.total_tokens} total tokens"
        )

    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
        """Called when any agent starts."""
        self.event_counter += 1
        print(
            f">>> Event {self.event_counter}: Agent {agent.name} started. "
            f"Usage: {self._usage_to_str(context.usage)}"
        )

    async def on_llm_start(
        self,
        context: RunContextWrapper,
        agent: Agent,
        system_prompt: Optional[str],
        input_items: list[TResponseInputItem],
    ) -> None:
        """Called when LLM inference starts."""
        self.event_counter += 1
        print(
            f">>> Event {self.event_counter}: LLM started. Usage: {self._usage_to_str(context.usage)}"
        )

    async def on_llm_end(
        self, context: RunContextWrapper, agent: Agent, response: ModelResponse
    ) -> None:
        """Called when LLM inference completes."""
        self.event_counter += 1
        print(
            f">>> Event {self.event_counter}: LLM ended. Usage: {self._usage_to_str(context.usage)}"
        )

        # Send to Langfuse if enabled
        if self.enable_langfuse and self.langfuse_client:
            try:
                # Langfuse auto-tracks via OpenInference instrumentation
                # Manual tracking here if needed for custom metrics
                pass
            except Exception as e:
                print(f"Warning: Langfuse tracking failed: {e}")

    async def on_agent_end(self, context: RunContextWrapper, agent: Agent, output: Any) -> None:
        """Called when agent completes."""
        self.event_counter += 1
        output_type = type(output).__name__
        print(
            f">>> Event {self.event_counter}: Agent {agent.name} ended with {output_type}. "
            f"Usage: {self._usage_to_str(context.usage)}"
        )

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool: Tool) -> None:
        """Called when tool execution starts."""
        self.event_counter += 1
        tool_name = getattr(context, "tool_name", tool.name)
        tool_args = getattr(context, "tool_arguments", "{}")
        print(
            f">>> Event {self.event_counter}: Tool {tool_name} started. "
            f"Args: {tool_args}. Usage: {self._usage_to_str(context.usage)}"
        )

    async def on_tool_end(
        self, context: RunContextWrapper, agent: Agent, tool: Tool, result: str
    ) -> None:
        """Called when tool execution completes."""
        self.event_counter += 1
        tool_name = getattr(context, "tool_name", tool.name)
        result_preview = result[:100] if result else "None"
        print(
            f">>> Event {self.event_counter}: Tool {tool_name} ended. "
            f"Result: {result_preview}... Usage: {self._usage_to_str(context.usage)}"
        )

    async def on_handoff(
        self, context: RunContextWrapper, from_agent: Agent, to_agent: Agent
    ) -> None:
        """Called when control is handed off between agents."""
        self.event_counter += 1
        print(
            f">>> Event {self.event_counter}: Handoff from {from_agent.name} to {to_agent.name}. "
            f"Usage: {self._usage_to_str(context.usage)}"
        )


def create_agent_hooks(agent_name: str) -> LangflowAgentHooks:
    """
    Factory function to create agent hooks.

    Args:
        agent_name: Display name for the agent

    Returns:
        Configured agent hooks instance
    """
    return LangflowAgentHooks(display_name=agent_name)


def create_run_hooks(enable_langfuse: bool = True) -> LangflowRunHooks:
    """
    Factory function to create run hooks.

    Args:
        enable_langfuse: Whether to enable Langfuse tracking

    Returns:
        Configured run hooks instance
    """
    return LangflowRunHooks(enable_langfuse=enable_langfuse)
