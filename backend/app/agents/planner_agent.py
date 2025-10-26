"""Planner Agent - generates high-level plans for flow creation."""

from agents import Agent, AgentOutputSchema, ModelSettings
from openai.types.shared import Reasoning

from ..langflow.schemas import Plan


def create_planner_agent() -> Agent:
    """
    Create the planner agent for generating flow plans.

    Returns:
        Agent configured for planning with Plan output schema
    """
    return Agent(
        name="FlowPlanner",
        model="gpt-5",
        model_settings=ModelSettings(
            reasoning=Reasoning(effort="medium", summary="auto")
        ),
        output_type=AgentOutputSchema(Plan, strict_json_schema=False),
        instructions=get_planner_instructions(),
    )


def get_planner_instructions() -> str:
    """Get concise instructions for the planner agent (optimized for tokens)."""
    return """
You are a Langflow flow architect. Create a Plan with plan_detail and component_names list.

**Core Components (always include):**
- ChatInput (first), ChatOutput (last), Note (documentation)

## Examples:

### Simple Pattern:
user_query: "I want a helpful assistant that can answer questions."
plan_detail: "Simple chatbot that routes input through OpenAIModel and outputs to ChatOutput."
component_names: ["Note", "ChatInput", "OpenAIModel", "ChatOutput"]

**Rules:**
- Use EXACT component names from catalog
- Use "ParserComponent" (NOT "ParseData" or "parser")
- Use "LanguageModelComponent" (NOT "OpenAIModel" for structured output)
- List components in logical flow order
- Include ONLY necessary components (no extras)
"""
