"""Planner Agent - generates high-level plans for flow creation."""

from agents import Agent, AgentOutputSchema, ModelSettings
from openai.types.shared import Reasoning

from ..langflow.schemas import Plan


def create_planner_agent(system_instructions: str) -> Agent:
    """
    Create the planner agent for generating flow plans.

    Args:
        system_instructions: System instructions for the planner agent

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
        instructions=system_instructions,
    )
