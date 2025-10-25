"""
Flow builder utilities for assembling Langflow flows.

Handles edge creation, flow assembly, and positioning logic.
"""

from typing import Any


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

        Returns:
            Edge dictionary
        """
        # Determine output types based on source type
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
            str(source_handle_data).replace("'", "œ").replace(", ", ",").replace(": ", ":")
        )
        target_handle_str = (
            str(target_handle_data).replace("'", "œ").replace(", ", ",").replace(": ", ":")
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
        """
        edge = self.create_edge(
            source_id=source_id,
            source_handle=source_handle,
            source_type=source_type,
            target_id=target_id,
            target_field=target_field,
            target_types=target_types,
            target_type=target_type,
        )
        self.edges.append(edge)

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
