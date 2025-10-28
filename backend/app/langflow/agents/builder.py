"""
Builder Agent - Converts FlowSpec to Langflow JSON using function tools.

This agent takes a FlowSpec (from Planner) and orchestrates the construction
of Langflow JSON through deterministic function tools.
"""

from typing import Any

from agents import Agent, ModelSettings, function_tool
from pydantic import BaseModel

from app.langflow.flow_builder import FlowBuilder, calculate_grid_position
from app.langflow.node_templates import (
    AgentNode,
    CalculatorNode,
    ChatOutputNode,
    NoteNode,
    PromptNode,
)
from app.langflow.schemas import (
    AgentNodeSpec,
    ChatOutputNodeSpec,
    FlowSpec,
    NoteNodeSpec,
    PromptNodeSpec,
    ToolNodeSpec,
)


class FlowBuildResult(BaseModel):
    """Result from building a Langflow flow."""

    success: bool
    flow_json: dict[str, Any] | None = None
    error_message: str | None = None
    node_count: int = 0
    edge_count: int = 0


# These tools are deterministic helpers that the Builder Agent can call
@function_tool(strict_mode=False)
def create_note_node(
    content: str, index: int, width: int = 324, height: int = 600
) -> dict[str, Any]:
    """
    Create a Note node for documentation.

    Args:
        content: The text content for the note
        index: Position index in the flow (for layout calculation)
        width: Width of the note node in pixels
        height: Height of the note node in pixels

    Returns:
        Node dictionary with id and configuration
    """
    position = calculate_grid_position(
        index=index, columns=5, spacing_x=450, spacing_y=400, offset_x=700, offset_y=70
    )
    node = NoteNode.create(description=content, position=position, size=(width, height))
    return {"id": node["id"], "type": "note", "node": node}


@function_tool(strict_mode=False)
def create_calculator_node(index: int) -> dict[str, Any]:
    """
    Create a Calculator tool node.

    Args:
        index: Position index in the flow (for layout calculation)

    Returns:
        Node dictionary with id and configuration
    """
    position = calculate_grid_position(
        index=index, columns=5, spacing_x=450, spacing_y=400, offset_x=700, offset_y=70
    )
    node = CalculatorNode.create(position=position)
    return {"id": node["id"], "type": "CalculatorComponent", "node": node}


@function_tool(strict_mode=False)
def create_prompt_node(
    template_text: str,
    custom_fields: list[str],
    index: int,
    field_values: dict[str, str] | None = None,
) -> dict[str, Any]:
    """
    Create a Prompt node with dynamic variables.

    Args:
        template_text: Template string with {variable} placeholders
        custom_fields: List of variable names used in the template
        index: Position index in the flow (for layout calculation)
        field_values: Optional default values for the fields

    Returns:
        Node dictionary with id and configuration
    """
    position = calculate_grid_position(
        index=index, columns=5, spacing_x=450, spacing_y=400, offset_x=700, offset_y=70
    )
    node = PromptNode.create(
        template_text=template_text,
        custom_fields=custom_fields,
        field_values=field_values or {},
        position=position,
    )
    return {"id": node["id"], "type": "Prompt", "node": node}


@function_tool(strict_mode=False)
def create_agent_node(
    system_prompt: str,
    index: int,
    model_name: str = "gpt-4.1",
    temperature: float = 0.1,
) -> dict[str, Any]:
    """
    Create an Agent node.

    Args:
        system_prompt: Instructions for the agent
        index: Position index in the flow (for layout calculation)
        model_name: LLM model to use (default: gpt-4.1)
        temperature: Sampling temperature 0.0-2.0 (default: 0.1)

    Returns:
        Node dictionary with id and configuration
    """
    position = calculate_grid_position(
        index=index, columns=5, spacing_x=450, spacing_y=400, offset_x=700, offset_y=70
    )
    node = AgentNode.create(
        system_prompt=system_prompt,
        model_name=model_name,
        temperature=temperature,
        position=position,
    )
    return {"id": node["id"], "type": "Agent", "node": node}


@function_tool(strict_mode=False)
def create_chat_output_node(index: int) -> dict[str, Any]:
    """
    Create a ChatOutput node for displaying results.

    Args:
        index: Position index in the flow (for layout calculation)

    Returns:
        Node dictionary with id and configuration
    """
    position = calculate_grid_position(
        index=index, columns=5, spacing_x=450, spacing_y=400, offset_x=700, offset_y=70
    )
    node = ChatOutputNode.create(position=position)
    return {"id": node["id"], "type": "ChatOutput", "node": node}


@function_tool(strict_mode=False)
def build_complete_flow(flow_spec_json: str) -> dict[str, Any]:
    """
    Build a complete Langflow flow from a FlowSpec JSON.

    This is the main tool that orchestrates the entire build process.

    Args:
        flow_spec_json: JSON string representation of FlowSpec

    Returns:
        Complete Langflow flow JSON ready for API
    """
    import json

    # Parse FlowSpec from JSON
    spec_dict = json.loads(flow_spec_json)
    spec = FlowSpec(**spec_dict)

    builder = FlowBuilder(name=spec.name, description=spec.description)

    # Track created nodes with their IDs for edge creation
    node_ids: list[str] = []
    node_types: list[str] = []

    # Create nodes based on their positions in the spec
    for index, node_spec in enumerate(spec.nodes):
        position = calculate_grid_position(
            index=index,
            columns=5,
            spacing_x=450,
            spacing_y=400,
            offset_x=700,
            offset_y=70,
        )

        if isinstance(node_spec, NoteNodeSpec):
            node = NoteNode.create(
                description=node_spec.content,
                position=position,
                size=(node_spec.width or 324, node_spec.height or 600),
            )
            node_ids.append(node["id"])
            node_types.append("note")
            builder.add_node(node)

        elif isinstance(node_spec, ToolNodeSpec):
            if node_spec.tool_name == "Calculator":
                node = CalculatorNode.create(position=position)
                node_ids.append(node["id"])
                node_types.append("CalculatorComponent")
                builder.add_node(node)

        elif isinstance(node_spec, PromptNodeSpec):
            node = PromptNode.create(
                template_text=node_spec.template_text,
                custom_fields=node_spec.custom_fields,
                field_values=node_spec.field_values or {},
                position=position,
            )
            node_ids.append(node["id"])
            node_types.append("Prompt")
            builder.add_node(node)

        elif isinstance(node_spec, AgentNodeSpec):
            node = AgentNode.create(
                system_prompt=node_spec.system_prompt,
                model_name=node_spec.model_name or "gpt-4.1",
                temperature=node_spec.temperature or 0.1,
                position=position,
            )
            node_ids.append(node["id"])
            node_types.append("Agent")
            builder.add_node(node)

        elif isinstance(node_spec, ChatOutputNodeSpec):
            node = ChatOutputNode.create(position=position)
            node_ids.append(node["id"])
            node_types.append("ChatOutput")
            builder.add_node(node)

    # Create edges based on connection types
    for edge_spec in spec.edges:
        source_id = node_ids[edge_spec.source_node_index]
        source_type = node_types[edge_spec.source_node_index]
        target_id = node_ids[edge_spec.target_node_index]

        if edge_spec.connection_type == "prompt_to_agent":
            builder.add_edge(
                source_id=source_id,
                source_handle="prompt",
                source_type="Prompt",
                target_id=target_id,
                target_field="input_value",
                target_types=["Message"],
                target_type="str",
            )

        elif edge_spec.connection_type == "tool_to_agent":
            builder.add_edge(
                source_id=source_id,
                source_handle="component_as_tool",
                source_type=source_type,
                target_id=target_id,
                target_field="tools",
                target_types=["Tool"],
                target_type="other",
            )

        elif edge_spec.connection_type == "agent_to_output":
            builder.add_edge(
                source_id=source_id,
                source_handle="response",
                source_type="Agent",
                target_id=target_id,
                target_field="input_value",
                target_types=["Data", "DataFrame", "Message"],
                target_type="other",
            )

    # Build and return the complete flow
    return builder.build(tags=spec.tags or [])


BUILDER_INSTRUCTIONS = """
You are a Langflow flow builder agent. Your job is to convert a FlowSpec into
a complete Langflow JSON using the provided tools.

## Your Task

When you receive a FlowSpec (structured data with nodes and edges), use the
build_complete_flow tool to generate the complete Langflow JSON.

## Process

1. Receive FlowSpec as input (it will be provided as a JSON string)
2. Call build_complete_flow with the FlowSpec JSON
3. Return the result as a FlowBuildResult

## Error Handling

If the build fails, return FlowBuildResult with:
- success: False
- error_message: Detailed error description
- flow_json: None

If successful, return FlowBuildResult with:
- success: True
- flow_json: Complete Langflow flow dictionary
- node_count: Number of nodes created
- edge_count: Number of edges created
- error_message: None

You are a deterministic builder - the tools handle all the logic, you just
orchestrate the calls.
"""


def create_builder_agent() -> Agent[Any]:
    """
    Create builder agent that converts FlowSpec to Langflow JSON.

    The builder uses function tools to create nodes and edges deterministically.
    This agent is primarily an orchestrator that calls the build_complete_flow tool.

    Returns:
        Agent configured for flow building with FlowBuildResult output
    """
    from app.langflow.agents.hooks import create_agent_hooks

    return Agent(
        name="FlowBuilder",
        model="gpt-4o-mini",  # Simple orchestration, mini is sufficient
        model_settings=ModelSettings(
            temperature=0.0,  # Deterministic building
        ),
        # NOTE: No output_type when used in handoff workflow - orchestrator manages final output
        instructions=BUILDER_INSTRUCTIONS,
        tools=[build_complete_flow],
        hooks=create_agent_hooks("FlowBuilder"),
    )


async def build_flow_with_agent(flow_spec: FlowSpec) -> dict[str, Any]:
    """
    Use agent-based building to convert FlowSpec to Langflow JSON.

    Args:
        flow_spec: Flow specification from Planner agent

    Returns:
        Complete Langflow flow JSON ready for API

    Raises:
        ValueError: If builder fails to create valid flow
    """
    from agents import Runner

    builder = create_builder_agent()

    # Convert FlowSpec to JSON for tool consumption
    flow_spec_json = flow_spec.model_dump_json()

    # Run builder agent with single turn
    result = await Runner.run(
        starting_agent=builder,
        input=f"Build Langflow flow from this FlowSpec: {flow_spec_json}",
        max_turns=2,  # 1 turn to call tool, 1 turn to return result
    )

    build_result = result.final_output

    # Type safety check
    if not isinstance(build_result, FlowBuildResult):
        raise TypeError(
            f"Expected FlowBuildResult from builder agent, got {type(build_result)}"
        )

    # Check if build succeeded
    if not build_result.success or build_result.flow_json is None:
        raise ValueError(f"Flow build failed: {build_result.error_message}")

    return build_result.flow_json
