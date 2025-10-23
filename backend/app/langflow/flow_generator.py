"""
Build Langflow flows from specifications.

Takes a FlowSpec from the LLM and constructs the actual flow JSON
using the node templates.
"""

from typing import Any

from .flow_builder import FlowBuilder, calculate_grid_position
from .node_templates import (
    AgentNode,
    CalculatorNode,
    ChatOutputNode,
    NoteNode,
    PromptNode,
)
from .schemas import (
    AgentNodeSpec,
    ChatOutputNodeSpec,
    FlowSpec,
    NoteNodeSpec,
    PromptNodeSpec,
    ToolNodeSpec,
)


def build_flow_from_spec(spec: FlowSpec) -> dict[str, Any]:
    """
    Build a complete Langflow flow from a FlowSpec.

    Args:
        spec: Flow specification from LLM

    Returns:
        Complete flow JSON ready for Langflow API
    """
    builder = FlowBuilder(name=spec.name, description=spec.description)

    # Track created nodes with their IDs for edge creation
    node_ids: list[str] = []
    node_types: list[str] = []

    # Create nodes based on their positions in the spec
    for index, node_spec in enumerate(spec.nodes):
        # Calculate position in a left-to-right flow layout
        position = calculate_grid_position(
            index=index,
            columns=5,  # 5 nodes per row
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
