"""
Flow builder utilities for assembling Langflow flows.

Handles edge creation, flow assembly, and positioning logic.
"""

import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)


class FlowBuilder:
    """Builder class for creating complete Langflow flows."""

    def __init__(self, name: str, description: str):
        """Initialize a flow builder."""
        self.name = name
        self.description = description
        self.nodes: list[dict[str, Any]] = []
        self.edges: list[dict[str, Any]] = []

    def add_node(self, node: dict[str, Any]) -> str:
        """
        Add a node to the flow.

        Args:
            node: Node dictionary from a node template

        Returns:
            The node's ID
        """
        self.nodes.append(node)
        return node["id"]

    def create_edge(
        self,
        source_id: str,
        source_handle: str,
        source_type: str,
        target_id: str,
        target_field: str,
        target_types: list[str],
        target_type: str = "other",
        source_output_types: list[str] | None = None,
    ) -> dict[str, Any]:
        """
        Create an edge connecting two nodes.

        Args:
            source_id: Source node ID
            source_handle: Source output name (e.g., "prompt", "response", "component_as_tool")
            source_type: Source node type (e.g., "Prompt", "Agent", "CalculatorComponent")
            target_id: Target node ID
            target_field: Target input field name (e.g., "input_value", "tools")
            target_types: List of accepted input types (e.g., ["Message"], ["Tool"])
            target_type: Target field type (default "other")
            source_output_types: Optional explicit output types (if None, will be inferred)

        Returns:
            Edge dictionary
        """
        # Use provided output types if available, otherwise infer
        if source_output_types:
            output_types = source_output_types
        elif source_handle == "component_as_tool":
            # Special case: component_as_tool output always means Tool type
            output_types = ["Tool"]
        else:
            # Fallback to default mapping
            output_type_map = {
                "Prompt": ["Message"],
                "Agent": ["Message"],
                "CalculatorComponent": ["Tool"],
                "ChatOutput": ["Message"],
            }
            output_types = output_type_map.get(source_type, ["Message"])

        source_handle_data = {
            "dataType": source_type,
            "id": source_id,
            "name": source_handle,
            "output_types": output_types,
        }

        target_handle_data = {
            "fieldName": target_field,
            "id": target_id,
            "inputTypes": target_types,
            "type": target_type,
        }

        # Convert handle data to encoded strings (no spaces, matching Langflow format)
        source_handle_str = (
            str(source_handle_data)
            .replace("'", "œ")
            .replace(", ", ",")
            .replace(": ", ":")
        )
        target_handle_str = (
            str(target_handle_data)
            .replace("'", "œ")
            .replace(", ", ",")
            .replace(": ", ":")
        )

        # Generate edge ID with full handle strings (matching Langflow format)
        edge_id = f"reactflow__edge-{source_id}{source_handle_str}-{target_id}{target_handle_str}"

        return {
            "animated": False,
            "data": {
                "sourceHandle": source_handle_data,
                "targetHandle": target_handle_data,
            },
            "id": edge_id,
            "selected": False,
            "source": source_id,
            "sourceHandle": source_handle_str,
            "target": target_id,
            "targetHandle": target_handle_str,
            "className": "",
        }

    def add_edge(
        self,
        source_id: str,
        source_handle: str,
        source_type: str,
        target_id: str,
        target_field: str,
        target_types: list[str],
        target_type: str = "other",
        source_output_types: list[str] | None = None,
    ) -> None:
        """
        Add an edge to the flow.

        Args:
            source_id: Source node ID
            source_handle: Source output name
            source_type: Source node type
            target_id: Target node ID
            target_field: Target input field name
            target_types: List of accepted input types
            target_type: Target field type
            source_output_types: Optional explicit output types from source
        """
        edge = self.create_edge(
            source_id=source_id,
            source_handle=source_handle,
            source_type=source_type,
            target_id=target_id,
            target_field=target_field,
            target_types=target_types,
            target_type=target_type,
            source_output_types=source_output_types,
        )
        self.edges.append(edge)

    def _find_node(self, node_id: str) -> Optional[dict[str, Any]]:
        """Find a node by ID."""
        for node in self.nodes:
            if node["id"] == node_id:
                return node
        return None

    def _get_output_info_from_registry(
        self, component: Any, output_name: str
    ) -> tuple[str, list[str]]:
        """
        Extract output information from component's raw_template.

        Args:
            component: ComponentMetadata from registry
            output_name: Name of the output to look up

        Returns:
            Tuple of (output_name, output_types list)
        """
        if not component or not component.raw_template:
            return output_name, ["Message"]

        # Special case: component_as_tool output
        # When components are used as tools, Langflow adds a special output
        if output_name == "component_as_tool":
            # Check if any output has tool_mode=true
            outputs = component.raw_template.get("outputs", [])
            for output in outputs:
                if output.get("tool_mode", False):
                    return "component_as_tool", ["Tool"]
            # If no tool_mode found, still return Tool type for component_as_tool
            return "component_as_tool", ["Tool"]

        # Regular output lookup
        outputs = component.raw_template.get("outputs", [])
        for output in outputs:
            if output.get("name") == output_name:
                return output_name, output.get("types", ["Message"])

        # If not found, return defaults
        return output_name, ["Message"]

    def _get_input_info_from_registry(
        self, component: Any, field_name: str
    ) -> tuple[list[str], str]:
        """
        Extract input information from component's raw_template.

        Args:
            component: ComponentMetadata from registry
            field_name: Name of the input field

        Returns:
            Tuple of (input_types list, field_type string)
        """
        if not component or not component.raw_template:
            return ["Message"], "other"

        template = component.raw_template.get("template", {})
        field_data = template.get(field_name, {})

        if not isinstance(field_data, dict):
            return ["Message"], "other"

        input_types = field_data.get("input_types", ["Message"])
        field_type = field_data.get("type", "other")

        return input_types, field_type

    def _find_compatible_input_field(
        self, target_comp: Any, source_output_types: list[str]
    ) -> Optional[tuple[str, list[str], str]]:
        """
        Find a compatible input field on target component for the given output types.

        Args:
            target_comp: ComponentMetadata from registry
            source_output_types: List of types that source outputs

        Returns:
            Tuple of (field_name, input_types, field_type) or None if no match
        """
        if not target_comp or not target_comp.raw_template:
            return None

        template = target_comp.raw_template.get("template", {})
        compatible_fields = []

        # Find all compatible fields
        for field_name, field_data in template.items():
            if not isinstance(field_data, dict):
                continue

            # Skip internal/code fields
            if field_name in ["code", "_type"]:
                continue

            input_types = field_data.get("input_types", [])
            field_type = field_data.get("type", "other")

            # Check if any source output type matches any input type
            if set(source_output_types) & set(input_types):
                compatible_fields.append((field_name, input_types, field_type))

        if not compatible_fields:
            return None

        # Prioritize "input_value" if it exists in compatible fields
        for field_name, input_types, field_type in compatible_fields:
            if field_name == "input_value":
                return field_name, input_types, field_type

        # Otherwise return first compatible field
        return compatible_fields[0]

    def add_edge_auto(
        self,
        source_id: str,
        target_id: str,
        connection_hint: Optional[str],
        registry: Any,
    ) -> None:
        """
        Automatically create edge between nodes based on their types.

        Uses ComponentRegistry to extract output and input metadata from raw_template,
        then finds compatible connections by matching output types with input types.

        Args:
            source_id: Source node ID
            target_id: Target node ID
            connection_hint: Optional hint for connection type (currently unused)
            registry: ComponentRegistry for looking up component metadata
        """
        # Find the nodes
        source_node = self._find_node(source_id)
        target_node = self._find_node(target_id)

        if not source_node or not target_node:
            logger.error(
                f"Could not find nodes: source={source_id}, target={target_id}"
            )
            return

        # Get node types
        source_type = source_node.get("data", {}).get("type", "")
        target_type = target_node.get("data", {}).get("type", "")

        logger.info(f"Auto-connecting {source_type} → {target_type}")

        # Skip note nodes (they don't have outputs)
        if source_type == "note":
            logger.warning("Note nodes don't have outputs, skipping edge")
            return

        # Get component metadata from registry
        source_comp = registry.get_component(source_type)
        target_comp = registry.get_component(target_type)

        if not source_comp or not target_comp:
            logger.error(
                f"Could not find components in registry: source={source_type}, target={target_type}"
            )
            return

        # Step 1: Determine which output to use from source
        # Check if node has a selected_output preference
        selected_output = source_node.get("data", {}).get("selected_output")

        if selected_output:
            # Use the explicitly selected output
            source_handle = selected_output
        elif source_comp.outputs:
            # Use first output as default
            source_handle = source_comp.outputs[0].name
        else:
            # Fallback for components without outputs metadata
            source_handle = "output"
            logger.warning(
                f"No outputs found for {source_type}, using fallback 'output'"
            )

        # Step 2: Get source output types from raw_template
        _, source_output_types = self._get_output_info_from_registry(
            source_comp, source_handle
        )

        # Step 3: Find compatible input field on target
        compatible_match = self._find_compatible_input_field(
            target_comp, source_output_types
        )

        if compatible_match:
            target_field, target_input_types, target_field_type = compatible_match
        else:
            # Fallback: try to use "input_value" with generic types
            logger.warning(
                f"No compatible input found for {target_type}, using fallback"
            )
            target_field = "input_value"
            target_input_types = ["Message", "Data", "DataFrame"]
            target_field_type = "other"

        # Step 4: Create the edge
        self.add_edge(
            source_id=source_id,
            source_handle=source_handle,
            source_type=source_type,
            target_id=target_id,
            target_field=target_field,
            target_types=target_input_types,
            target_type=target_field_type,
            source_output_types=source_output_types,
        )

        logger.info(
            f"Created edge: {source_type}.{source_handle} ({source_output_types}) → "
            f"{target_type}.{target_field} ({target_input_types})"
        )

    def build(
        self,
        tags: list[str] | None = None,
        user_id: str | None = None,
        folder_id: str | None = None,
    ) -> dict[str, Any]:
        """
        Build the complete flow JSON.

        Args:
            tags: Optional list of tags for the flow
            user_id: Optional user ID
            folder_id: Optional folder ID

        Returns:
            Complete flow dictionary ready for Langflow API
        """
        if tags is None:
            tags = []

        flow = {
            "name": self.name,
            "description": self.description,
            "icon": None,
            "icon_bg_color": None,
            "gradient": None,
            "data": {
                "nodes": self.nodes,
                "edges": self.edges,
                "viewport": {"zoom": 0.56, "x": -333, "y": 141},
            },
            "is_component": False,
            "webhook": False,
            "endpoint_name": None,
            "tags": tags,
            "locked": False,
            "mcp_enabled": True,
            "action_name": None,
            "action_description": None,
            "access_type": "PRIVATE",
        }

        if user_id:
            flow["user_id"] = user_id
        if folder_id:
            flow["folder_id"] = folder_id

        return flow


def calculate_grid_position(
    index: int,
    columns: int = 3,
    spacing_x: int = 450,
    spacing_y: int = 400,
    offset_x: int = 700,
    offset_y: int = 70,
) -> tuple[float, float]:
    """
    Calculate grid position for a node.

    Args:
        index: Node index (0-based)
        columns: Number of columns in the grid
        spacing_x: Horizontal spacing between nodes
        spacing_y: Vertical spacing between nodes
        offset_x: X offset for the entire grid
        offset_y: Y offset for the entire grid

    Returns:
        (x, y) position tuple
    """
    row = index // columns
    col = index % columns
    x = offset_x + (col * spacing_x)
    y = offset_y + (row * spacing_y)
    return (float(x), float(y))
