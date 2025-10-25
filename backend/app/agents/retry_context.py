"""Retry Context Creator - prepares context for error fixing."""

from typing import Any, Dict, List

from ..langflow.schemas import FlowSpec, ValidationResult
from ..flow_state import FlowSessionState


def create_retry_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    original_flow_spec: FlowSpec,
    validation_result: ValidationResult,
    component_schemas: Dict[str, Any],
) -> str:
    """
    Create retry context for fixing validation errors.

    Args:
        conversation_history: List of conversation messages
        current_state: Current flow session state
        original_flow_spec: The FlowSpec that failed validation
        validation_result: Validation errors and warnings
        component_schemas: Component schemas for reference

    Returns:
        Formatted retry context string
    """
    context_parts = []

    # Add error summary
    context_parts.append("## Validation Errors")
    if validation_result.errors:
        for i, error in enumerate(validation_result.errors, 1):
            context_parts.append(f"**Error {i}**: {error.message}")
            if error.node_index is not None:
                context_parts.append(f"  - Node Index: {error.node_index}")
            if error.suggested_fix:
                context_parts.append(f"  - Suggested Fix: {error.suggested_fix}")
            context_parts.append("")

    # Add warnings
    if validation_result.warnings:
        context_parts.append("## Validation Warnings")
        for i, warning in enumerate(validation_result.warnings, 1):
            context_parts.append(f"**Warning {i}**: {warning.message}")
            if warning.node_index is not None:
                context_parts.append(f"  - Node Index: {warning.node_index}")
            context_parts.append("")

    # Add original flow spec
    context_parts.append("## Original FlowSpec")
    context_parts.append(f"**Name**: {original_flow_spec.name}")
    context_parts.append(f"**Description**: {original_flow_spec.description}")
    context_parts.append(f"**Nodes**: {len(original_flow_spec.nodes)}")
    context_parts.append(f"**Edges**: {len(original_flow_spec.edges)}")

    # Add node details
    context_parts.append("\n### Nodes")
    for i, node in enumerate(original_flow_spec.nodes):
        context_parts.append(f"**Node {i}**: {node.node_type}")
        if hasattr(node, "system_prompt") and node.system_prompt:
            context_parts.append(f"  - System Prompt: {node.system_prompt[:100]}...")
        if hasattr(node, "template_text") and node.template_text:
            context_parts.append(f"  - Template: {node.template_text[:100]}...")
        context_parts.append("")

    # Add edge details
    context_parts.append("### Edges")
    for i, edge in enumerate(original_flow_spec.edges):
        context_parts.append(
            f"**Edge {i}**: {edge.source_node_index} → {edge.target_node_index} ({edge.connection_type})"
        )

    # Add component schemas for reference
    context_parts.append("\n## Component Schemas")
    for component_name, schema in component_schemas.items():
        context_parts.append(f"### {component_name}")
        context_parts.append(
            f"**Description**: {schema.get('description', 'No description')}"
        )
        context_parts.append("")

    # Add retry instructions
    context_parts.append("## Retry Instructions")
    context_parts.append("""
Fix the validation errors in the FlowSpec:

1. **Address all errors**: Fix every validation error listed above
2. **Preserve intent**: Keep the original user requirements
3. **Maintain structure**: Keep the overall flow structure
4. **Fix connections**: Ensure all edges are valid
5. **Complete fields**: Fill in all required fields
6. **Test logic**: Ensure the flow will work end-to-end

Guidelines:
- Don't introduce new errors
- Keep changes minimal and focused
- Ensure ChatInput → ... → ChatOutput path exists
- Use appropriate connection types
- Validate all node indices in edges
""")

    # Add conversation context
    if conversation_history:
        context_parts.append("\n## User Requirements")
        latest_user_msg = None
        for msg in reversed(conversation_history):
            if msg.get("role") == "user":
                latest_user_msg = msg.get("content", "")
                break
        if latest_user_msg:
            context_parts.append(f"**Original Request**: {latest_user_msg}")

    return "\n".join(context_parts)
