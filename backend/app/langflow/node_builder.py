"""
Node builder using ComponentRegistry.

Replaces hardcoded node_templates.py by building nodes directly from
component data fetched from Langflow API.
"""

import logging
import uuid
from typing import Any, Optional

from app.langflow.node_library.registry import ComponentRegistry

logger = logging.getLogger(__name__)


def generate_node_id(component_type: str) -> str:
    """Generate unique node ID in Langflow format"""
    suffix = "".join(
        [
            chr(ord("a") + (int(c, 16) % 26)) if c.isdigit() else c
            for c in str(uuid.uuid4())[:5]
        ]
    )
    return f"{component_type}-{suffix}"


def build_node_from_registry(
    registry: ComponentRegistry,
    component_name: str,
    position: tuple[float, float] = (0, 0),
    field_values: Optional[dict[str, Any]] = None,
    custom_fields: Optional[list[str]] = None,
) -> dict[str, Any]:
    """
    Build a Langflow node using component data from registry.

    Args:
        registry: Initialized ComponentRegistry
        component_name: Name of component (e.g., "ChatInput", "Prompt", "OpenAI")
        position: (x, y) position tuple
        field_values: Optional dict of field names to values to set
        custom_fields: Optional list of custom field names (for Prompt Template components)

    Returns:
        Complete Langflow node structure ready to use in flow JSON

    Raises:
        ValueError: If component not found or raw_template missing
    """
    if field_values is None:
        field_values = {}

    # Get component metadata
    component = registry.get_component(component_name)
    if component is None:
        raise ValueError(f"Component '{component_name}' not found in registry")

    if component.raw_template is None:
        raise ValueError(
            f"Component '{component_name}' has no raw_template. Cache may need refreshing."
        )

    # Generate node ID
    node_id = generate_node_id(component_name)

    # Start with raw template as base
    raw = component.raw_template

    # Build the complete node structure
    node = {
        "data": {
            "id": node_id,
            "type": component_name,
            "node": {
                "template": raw.get("template", {}),
                "description": component.description,
                "base_classes": component.base_classes,
                "display_name": component.display_name,
                "documentation": raw.get("documentation", ""),
                "custom_fields": raw.get("custom_fields", {}),
                "output_types": raw.get("output_types", []),
                "pinned": False,
                "conditional_paths": [],
                "frozen": False,
                "outputs": raw.get("outputs", []),
                "field_order": raw.get("field_order", []),
                "beta": raw.get("beta", False),
                "edited": False,
                "legacy": raw.get("legacy", False),
                "lf_version": raw.get("lf_version", "1.6.5"),
                "metadata": raw.get("metadata", {}),
            },
            "description": component.description,
            "display_name": component.display_name,
        },
        "id": node_id,
        "position": {"x": position[0], "y": position[1]},
        "positionAbsolute": {"x": position[0], "y": position[1]},
        "selected": False,
        "type": "genericNode",
        "dragging": False,
        "width": 320,
        "height": 234,
        "measured": {"width": 320, "height": 234},
    }

    # Handle custom fields for Prompt Template components
    if component_name == "Prompt Template" and custom_fields:
        template = node["data"]["node"]["template"]

        # Set custom_fields in the node data
        node["data"]["node"]["custom_fields"] = {"template": custom_fields}

        # Add custom field inputs to the template
        for field_name in custom_fields:
            if field_name not in template:  # Don't overwrite existing fields
                template[field_name] = {
                    "advanced": False,
                    "display_name": field_name,
                    "dynamic": False,
                    "field_type": "str",
                    "fileTypes": [],
                    "file_path": "",
                    "info": "",
                    "input_types": ["Message", "Text"],
                    "list": False,
                    "load_from_db": False,
                    "multiline": True,
                    "name": field_name,
                    "placeholder": "",
                    "required": False,
                    "show": True,
                    "title_case": False,
                    "type": "str",
                    "value": field_values.get(field_name, ""),
                }

    # Apply field values if provided
    if field_values and "template" in node["data"]["node"]:
        template = node["data"]["node"]["template"]
        for field_name, field_value in field_values.items():
            if field_name in template and isinstance(template[field_name], dict):
                template[field_name]["value"] = field_value
            else:
                logger.warning(
                    f"Field '{field_name}' not found in template for {component_name}"
                )

    # Set selected output if component has outputs
    if component.outputs:
        node["data"]["selected_output"] = component.outputs[0].name

    # Add minimized flag for certain components
    if component_name in ["ChatInput", "ChatOutput"]:
        node["data"]["node"]["minimized"] = True

    # Add showNode flag for certain components
    if component_name in ["Agent", "LanguageModelComponent"]:
        node["data"]["showNode"] = True

    return node


def build_note_node(
    text: str, position: tuple[float, float] = (0, 0), background_color: str = "neutral"
) -> dict[str, Any]:
    """
    Build a note (documentation) node.

    Args:
        text: Markdown text content
        position: (x, y) position tuple
        background_color: Background color (neutral, transparent, etc.)

    Returns:
        Complete note node structure
    """
    node_id = generate_node_id("note")

    return {
        "data": {
            "id": node_id,
            "node": {
                "description": text,
                "display_name": "Read Me",
                "documentation": "",
                "template": {"backgroundColor": background_color},
            },
            "type": "note",
        },
        "id": node_id,
        "position": {"x": position[0], "y": position[1]},
        "positionAbsolute": {"x": position[0], "y": position[1]},
        "selected": False,
        "type": "noteNode",
        "dragging": False,
        "resizing": False,
        "width": 324,
        "height": 250,
        "measured": {"width": 324, "height": 250},
        "style": {"width": 324, "height": 250},
    }
