"""Flow Generator Agent - creates complete FlowSpec from plans."""

from typing import Any, Dict
from agents import Agent, AgentOutputSchema, ModelSettings
from openai.types.shared import Reasoning
from ..langflow.schemas import FlowSpec
from .flow_agent_context import get_flow_agent_system_prompt


def create_flow_agent(component_schemas: Dict[str, Any]) -> Agent:
    """
    Create the flow generator agent for creating FlowSpecs.

    Args:
        component_schemas: Dictionary of component schemas to include in system prompt

    Returns:
        Agent configured for flow generation with FlowSpec output schema
    """
    return Agent(
        name="FlowGenerator",
        model="gpt-5",
        model_settings=ModelSettings(
            reasoning=Reasoning(effort="medium", summary="auto")
        ),
        output_type=AgentOutputSchema(FlowSpec, strict_json_schema=False),
        instructions=get_flow_agent_system_prompt(component_schemas),
    )
