"""
Build Langflow flows from specifications.

Takes a FlowSpec from the LLM and constructs the actual flow JSON
using node templates from the ComponentRegistry.
"""

from typing import Any

from .flow_builder import FlowBuilder, calculate_grid_position
from .node_builder import build_node_from_registry, build_note_node
from .node_library.registry import ComponentRegistry
from .schemas import (
    AgentNodeSpec,
    ChatInputNodeSpec,
    ChatOutputNodeSpec,
    FlowSpec,
    NoteNodeSpec,
    OpenAIModelNodeSpec,
    PromptNodeSpec,
    ToolNodeSpec,
)


def build_flow_from_spec(spec: FlowSpec, registry: ComponentRegistry) -> dict[str, Any]:
    """
    Build a complete Langflow flow from a FlowSpec.

    Args:
        spec: Flow specification from LLM
        registry: ComponentRegistry with component templates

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

        if isinstance(node_spec, ChatInputNodeSpec):
            node = build_node_from_registry(
                registry,
                "ChatInput",
                position=position,
                field_values={"input_value": node_spec.input_value or ""},
            )
            node_ids.append(node["id"])
            node_types.append("ChatInput")
            builder.add_node(node)

        elif isinstance(node_spec, NoteNodeSpec):
            node = build_note_node(
                text=node_spec.content,
                position=position,
            )
            node_ids.append(node["id"])
            node_types.append("note")
            builder.add_node(node)

        elif isinstance(node_spec, ToolNodeSpec):
            if node_spec.tool_name == "Calculator":
                node = build_node_from_registry(
                    registry, "CalculatorComponent", position=position
                )
                node_ids.append(node["id"])
                node_types.append("CalculatorComponent")
                builder.add_node(node)

        elif isinstance(node_spec, PromptNodeSpec):
            # Build field values dict from the PromptNodeSpec
            field_values = {"template": node_spec.template_text}
            if node_spec.field_values:
                field_values.update(node_spec.field_values)

            node = build_node_from_registry(
                registry,
                "Prompt Template",
                position=position,
                field_values=field_values,
            )
            node_ids.append(node["id"])
            node_types.append("Prompt")
            builder.add_node(node)

        elif isinstance(node_spec, AgentNodeSpec):
            field_values = {
                "system_prompt": node_spec.system_prompt,
                "model_name": node_spec.model_name or "gpt-4o-mini",
                "temperature": node_spec.temperature or 0.7,
                # Don't set api_key - let Langflow use its configured key
            }
            node = build_node_from_registry(
                registry,
                "Agent",
                position=position,
                field_values=field_values,
            )
            node_ids.append(node["id"])
            node_types.append("Agent")
            builder.add_node(node)

        elif isinstance(node_spec, OpenAIModelNodeSpec):
            field_values = {
                "system_message": node_spec.system_message or "",
                "model_name": node_spec.model_name or "gpt-4o-mini",
                "temperature": node_spec.temperature or 0.1,
                # Don't set api_key - let Langflow use its configured key
            }
            node = build_node_from_registry(
                registry,
                "OpenAIModel",
                position=position,
                field_values=field_values,
            )
            node_ids.append(node["id"])
            node_types.append("OpenAIModel")
            builder.add_node(node)

        elif isinstance(node_spec, ChatOutputNodeSpec):
            node = build_node_from_registry(registry, "ChatOutput", position=position)
            node_ids.append(node["id"])
            node_types.append("ChatOutput")
            builder.add_node(node)

    # Create edges based on connection types
    for edge_spec in spec.edges:
        source_id = node_ids[edge_spec.source_node_index]
        source_type = node_types[edge_spec.source_node_index]
        target_id = node_ids[edge_spec.target_node_index]

        if edge_spec.connection_type == "input_to_prompt":
            # ChatInput → Prompt (for prompt template variables)
            # Get the first custom field from the target prompt node
            target_node_spec = spec.nodes[edge_spec.target_node_index]
            if (
                isinstance(target_node_spec, PromptNodeSpec)
                and target_node_spec.custom_fields
            ):
                target_field = target_node_spec.custom_fields[0]
            else:
                target_field = "user_input"  # Default fallback

            builder.add_edge(
                source_id=source_id,
                source_handle="message",
                source_type="ChatInput",
                target_id=target_id,
                target_field=target_field,
                target_types=["Message", "Text"],
                target_type="str",
            )

        elif edge_spec.connection_type == "input_to_agent":
            # ChatInput → Agent (direct user input)
            builder.add_edge(
                source_id=source_id,
                source_handle="message",
                source_type="ChatInput",
                target_id=target_id,
                target_field="input_value",
                target_types=["Message"],
                target_type="str",
            )

        elif edge_spec.connection_type == "input_to_model":
            # ChatInput → OpenAIModel (direct user input)
            builder.add_edge(
                source_id=source_id,
                source_handle="message",
                source_type="ChatInput",
                target_id=target_id,
                target_field="input_value",
                target_types=["Message"],
                target_type="str",
            )

        elif edge_spec.connection_type == "prompt_to_agent":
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

        elif edge_spec.connection_type == "model_to_output":
            # OpenAIModel → ChatOutput
            builder.add_edge(
                source_id=source_id,
                source_handle="text_output",
                source_type="OpenAIModel",
                target_id=target_id,
                target_field="input_value",
                target_types=["Data", "DataFrame", "Message"],
                target_type="other",
            )

        elif edge_spec.connection_type == "input_to_output":
            # ChatInput → ChatOutput (simple passthrough)
            builder.add_edge(
                source_id=source_id,
                source_handle="message",
                source_type="ChatInput",
                target_id=target_id,
                target_field="input_value",
                target_types=["Data", "DataFrame", "Message"],
                target_type="other",
            )

    # Build and return the complete flow
    return builder.build(tags=spec.tags or [])
