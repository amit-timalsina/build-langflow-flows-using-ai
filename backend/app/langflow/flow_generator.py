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
    ChatInputNodeSpec,
    ChatOutputNodeSpec,
    FlowSpec,
    GenericNodeSpec,
    NoteNodeSpec,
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

        # Handle special UI nodes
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

        elif isinstance(node_spec, ChatOutputNodeSpec):
            node = build_node_from_registry(registry, "ChatOutput", position=position)
            node_ids.append(node["id"])
            node_types.append("ChatOutput")
            builder.add_node(node)

        elif isinstance(node_spec, GenericNodeSpec):
            # Dynamic handling for ANY component
            component_name = node_spec.component_name

            # Verify component exists in registry
            if component_name not in registry.components:
                raise ValueError(f"Component '{component_name}' not found in registry")

            # Extract custom_fields for Prompt Template components
            custom_fields = None
            field_values = (
                node_spec.field_values.copy() if node_spec.field_values else {}
            )

            if component_name == "Prompt Template":
                # Check if custom_fields are specified in field_values
                if "custom_fields" in field_values:
                    custom_fields = field_values.pop("custom_fields")
                    if isinstance(custom_fields, str):
                        # Handle comma-separated string
                        custom_fields = [f.strip() for f in custom_fields.split(",")]
                    elif not isinstance(custom_fields, list):
                        custom_fields = [str(custom_fields)]

            # Build node with provided field values
            node = build_node_from_registry(
                registry,
                component_name,
                position=position,
                field_values=field_values,
                custom_fields=custom_fields,
            )

            # Apply tool mode configuration if requested
            if node_spec.tool_mode:
                # Ensure node structure exists
                if "node" not in node["data"]:
                    node["data"]["node"] = {}

                # Set tool_mode in node data
                node["data"]["node"]["tool_mode"] = True

                # Set selected_output to component_as_tool if not already set
                if (
                    "selected_output" not in node["data"]
                    or node["data"]["selected_output"] is None
                ):
                    node["data"]["selected_output"] = "component_as_tool"

            # Apply custom selected_output if specified
            if node_spec.selected_output:
                node["data"]["selected_output"] = node_spec.selected_output
            else:
                # Clear any default selected_output for non-tool components
                # This ensures automatic edge routing works correctly
                if "selected_output" in node["data"]:
                    node["data"]["selected_output"] = None

            node_ids.append(node["id"])
            node_types.append(component_name)
            builder.add_node(node)

        else:
            raise ValueError(f"Unknown node spec type: {type(node_spec)}")

    # Create edges with explicit or automatic connection inference
    for edge_spec in spec.edges:
        source_id = node_ids[edge_spec.source_node_index]
        target_id = node_ids[edge_spec.target_node_index]

        # Use edge creation that supports both explicit and automatic connections
        builder.add_edge_from_spec(
            edge_spec=edge_spec,
            source_id=source_id,
            target_id=target_id,
            registry=registry,
        )

    # Build and return the complete flow
    return builder.build(tags=spec.tags or [])
