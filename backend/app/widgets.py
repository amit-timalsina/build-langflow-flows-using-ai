"""Helper functions for creating ChatKit widgets for flow building interface."""

from typing import Any, Dict, List, Optional

from chatkit.widgets import Card, Text


def create_flow_status_widget(
    flow_name: str,
    status: str,
    message: str,
    flow_id: Optional[str] = None,
    node_count: int = 0,
    edge_count: int = 0,
    validation_attempts: int = 0,
    can_test: bool = False,
    can_view: bool = False,
) -> Card:
    """Create a flow status widget using ChatKit's Card widget."""
    # Status emoji mapping
    status_emoji = {
        "creating": "🔨",
        "validating": "🔍",
        "retrying": "🔄",
        "success": "✅",
        "failed": "❌",
    }
    emoji = status_emoji.get(status, "📋")

    # Build the content
    children = [
        Text(value=f"{emoji} **{flow_name}**", size="lg", weight="bold"),
        Text(value=message, size="md"),
        Text(
            value=f"Status: {status.title()} | Nodes: {node_count} | Edges: {edge_count}",
            size="sm",
            color="secondary",
        ),
    ]

    if flow_id:
        children.append(
            Text(value=f"Flow ID: `{flow_id}`", size="xs", color="secondary")
        )

    if validation_attempts > 0:
        children.append(
            Text(
                value=f"Validation attempts: {validation_attempts}",
                size="xs",
                color="secondary",
            )
        )

    return Card(children=children)


def create_flow_test_result_widget(
    flow_name: str,
    flow_id: str,
    test_input: str,
    test_output: Optional[str] = None,
    execution_time: Optional[float] = None,
    success: bool = True,
    error_message: Optional[str] = None,
    langflow_url: Optional[str] = None,
) -> Card:
    """Create a flow test result widget using ChatKit's Card widget."""
    from datetime import datetime

    emoji = "✅" if success else "❌"
    status_text = "Success" if success else "Failed"

    children = [
        Text(value=f"{emoji} **Test Result: {status_text}**", size="lg", weight="bold"),
        Text(value=f"Flow: {flow_name}", size="md"),
        Text(value=f"**Input:** {test_input}", size="sm"),
    ]

    if success and test_output:
        children.append(Text(value=f"**Output:** {test_output}", size="sm"))

    if error_message:
        children.append(
            Text(value=f"**Error:** {error_message}", size="sm", color="error")
        )

    if execution_time is not None:
        children.append(
            Text(
                value=f"Execution time: {execution_time:.2f}s",
                size="xs",
                color="secondary",
            )
        )

    children.append(
        Text(
            value=f"Tested at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            size="xs",
            color="secondary",
        )
    )

    if langflow_url:
        children.append(Text(value=f"[View in Langflow]({langflow_url})", size="sm"))

    return Card(children=children)


def create_validation_error_widget(
    flow_name: str,
    errors: List[Dict[str, Any]],
    warnings: List[Dict[str, Any]],
    validation_attempts: int,
    max_attempts: int = 3,
    technical_details: Optional[str] = None,
) -> Card:
    """Create a validation error widget using ChatKit's Card widget."""
    children = [
        Text(
            value=f"❌ **Validation Failed for {flow_name}**", size="lg", weight="bold"
        ),
        Text(
            value=f"Attempts: {validation_attempts}/{max_attempts}",
            size="md",
            color="secondary",
        ),
    ]

    if errors:
        children.append(
            Text(value=f"**Errors ({len(errors)}):**", size="md", weight="bold")
        )
        for i, error in enumerate(errors[:5], 1):  # Show first 5 errors
            error_msg = error.get("message", str(error))
            children.append(Text(value=f"{i}. {error_msg}", size="sm", color="error"))

        if len(errors) > 5:
            children.append(
                Text(
                    value=f"... and {len(errors) - 5} more errors",
                    size="xs",
                    color="secondary",
                )
            )

    if warnings:
        children.append(
            Text(value=f"**Warnings ({len(warnings)}):**", size="md", weight="bold")
        )
        for i, warning in enumerate(warnings[:3], 1):  # Show first 3 warnings
            warning_msg = warning.get("message", str(warning))
            children.append(Text(value=f"{i}. {warning_msg}", size="sm"))

        if len(warnings) > 3:
            children.append(
                Text(
                    value=f"... and {len(warnings) - 3} more warnings",
                    size="xs",
                    color="secondary",
                )
            )

    if technical_details:
        children.append(Text(value="**Technical Details:**", size="sm", weight="bold"))
        children.append(Text(value=technical_details, size="xs", color="secondary"))

    return Card(children=children)


def create_flow_details_widget(
    flow_name: str,
    flow_id: str,
    description: str,
    nodes: List[Dict[str, Any]],
    edges: List[Dict[str, Any]],
    langflow_url: Optional[str] = None,
) -> Card:
    """Create a flow details widget using ChatKit's Card widget."""
    children = [
        Text(value=f"📋 **{flow_name}**", size="lg", weight="bold"),
        Text(value=description, size="md"),
        Text(
            value=f"Nodes: {len(nodes)} | Edges: {len(edges)}",
            size="sm",
            color="secondary",
        ),
        Text(value=f"Flow ID: `{flow_id}`", size="xs", color="secondary"),
    ]

    # Show node types
    if nodes:
        node_types: Dict[str, int] = {}
        for node in nodes:
            node_type = node.get("data", {}).get("type", "Unknown")
            node_types[node_type] = node_types.get(node_type, 0) + 1

        node_summary = ", ".join(
            [f"{count}× {ntype}" for ntype, count in node_types.items()]
        )
        children.append(Text(value=f"**Components:** {node_summary}", size="sm"))

    if langflow_url:
        children.append(Text(value=f"[View in Langflow]({langflow_url})", size="sm"))

    return Card(children=children)
