"""Deterministic flow validator for FlowSpec validation."""

from typing import Any

from .langflow.schemas import (
    AgentNodeSpec,
    ChatInputNodeSpec,
    ChatOutputNodeSpec,
    EdgeSpec,
    FlowSpec,
    NoteNodeSpec,
    OpenAIModelNodeSpec,
    PromptNodeSpec,
    ValidationError,
    ValidationResult,
)


def validate_flow_spec(flow_spec: FlowSpec) -> ValidationResult:
    """
    Validate a FlowSpec for structural and semantic correctness.

    Args:
        flow_spec: The FlowSpec to validate

    Returns:
        ValidationResult with errors and warnings
    """
    errors: list[ValidationError] = []
    warnings: list[ValidationError] = []

    # Basic structure validation
    if not flow_spec.name or not flow_spec.name.strip():
        errors.append(
            ValidationError(
                error_type="schema",
                severity="error",
                message="Flow name is required and cannot be empty",
            )
        )

    if not flow_spec.description or not flow_spec.description.strip():
        errors.append(
            ValidationError(
                error_type="schema",
                severity="error",
                message="Flow description is required and cannot be empty",
            )
        )

    if not flow_spec.nodes:
        errors.append(
            ValidationError(
                error_type="schema",
                severity="error",
                message="Flow must have at least one node",
            )
        )
        return ValidationResult(is_valid=False, errors=errors, warnings=warnings)

    # Validate nodes
    node_validation = _validate_nodes(flow_spec.nodes)
    errors.extend(node_validation["errors"])
    warnings.extend(node_validation["warnings"])

    # Validate edges
    edge_validation = _validate_edges(flow_spec.edges, len(flow_spec.nodes))
    errors.extend(edge_validation["errors"])
    warnings.extend(edge_validation["warnings"])

    # Validate flow structure
    structure_validation = _validate_flow_structure(flow_spec)
    errors.extend(structure_validation["errors"])
    warnings.extend(structure_validation["warnings"])

    return ValidationResult(is_valid=len(errors) == 0, errors=errors, warnings=warnings)


def _validate_nodes(nodes: list[Any]) -> dict[str, list[ValidationError]]:
    """Validate individual nodes."""
    errors: list[ValidationError] = []
    warnings: list[ValidationError] = []

    # Check for required ChatInput node
    has_chat_input = any(isinstance(node, ChatInputNodeSpec) for node in nodes)
    if not has_chat_input:
        errors.append(
            ValidationError(
                error_type="semantic",
                severity="error",
                message="Flow must have a ChatInput node for playground compatibility",
            )
        )

    # Check for required ChatOutput node
    has_chat_output = any(isinstance(node, ChatOutputNodeSpec) for node in nodes)
    if not has_chat_output:
        errors.append(
            ValidationError(
                error_type="semantic",
                severity="error",
                message="Flow must have a ChatOutput node to display results",
            )
        )

    # Check for multiple ChatInput/ChatOutput nodes
    chat_input_count = sum(1 for node in nodes if isinstance(node, ChatInputNodeSpec))
    if chat_input_count > 1:
        warnings.append(
            ValidationError(
                error_type="best_practice",
                severity="warning",
                message="Multiple ChatInput nodes detected - typically only one is needed",
            )
        )

    chat_output_count = sum(1 for node in nodes if isinstance(node, ChatOutputNodeSpec))
    if chat_output_count > 1:
        warnings.append(
            ValidationError(
                error_type="best_practice",
                severity="warning",
                message="Multiple ChatOutput nodes detected - typically only one is needed",
            )
        )

    # Validate individual node types
    for i, node in enumerate(nodes):
        node_errors = _validate_single_node(node, i)
        errors.extend(node_errors)

    return {"errors": errors, "warnings": warnings}


def _validate_single_node(node: Any, index: int) -> list[ValidationError]:
    """Validate a single node."""
    errors: list[ValidationError] = []

    if isinstance(node, PromptNodeSpec):
        # Validate prompt template
        if not node.template_text or not node.template_text.strip():
            errors.append(
                ValidationError(
                    error_type="schema",
                    severity="error",
                    message=f"Prompt node at index {index} must have template_text",
                    node_index=index,
                )
            )

        # Check for template variables
        if "{" in node.template_text and "}" in node.template_text:
            # Extract variables from template
            import re

            variables = re.findall(r"\{([^}]+)\}", node.template_text)
            if variables and not node.custom_fields:
                errors.append(
                    ValidationError(
                        error_type="schema",
                        severity="error",
                        message=f"Prompt node at index {index} has template variables but no custom_fields defined",
                        node_index=index,
                    )
                )

    elif isinstance(node, AgentNodeSpec):
        # Validate agent system prompt
        if not node.system_prompt or not node.system_prompt.strip():
            errors.append(
                ValidationError(
                    error_type="schema",
                    severity="error",
                    message=f"Agent node at index {index} must have system_prompt",
                    node_index=index,
                )
            )

    elif isinstance(node, OpenAIModelNodeSpec):
        # OpenAI model nodes are generally valid by default
        pass

    elif isinstance(node, NoteNodeSpec):
        # Validate note content
        if not node.content or not node.content.strip():
            errors.append(
                ValidationError(
                    error_type="schema",
                    severity="error",
                    message=f"Note node at index {index} must have content",
                    node_index=index,
                )
            )

    return errors


def _validate_edges(
    edges: list[EdgeSpec], node_count: int
) -> dict[str, list[ValidationError]]:
    """Validate edges between nodes."""
    errors: list[ValidationError] = []
    warnings: list[ValidationError] = []

    for i, edge in enumerate(edges):
        # Validate node indices
        if edge.source_node_index < 0 or edge.source_node_index >= node_count:
            errors.append(
                ValidationError(
                    error_type="schema",
                    severity="error",
                    message=f"Edge {i} has invalid source_node_index {edge.source_node_index} (must be 0-{node_count - 1})",
                )
            )

        if edge.target_node_index < 0 or edge.target_node_index >= node_count:
            errors.append(
                ValidationError(
                    error_type="schema",
                    severity="error",
                    message=f"Edge {i} has invalid target_node_index {edge.target_node_index} (must be 0-{node_count - 1})",
                )
            )

        # Check for self-loops
        if edge.source_node_index == edge.target_node_index:
            warnings.append(
                ValidationError(
                    error_type="best_practice",
                    severity="warning",
                    message=f"Edge {i} connects node to itself (self-loop)",
                )
            )

    return {"errors": errors, "warnings": warnings}


def _validate_flow_structure(flow_spec: FlowSpec) -> dict[str, list[ValidationError]]:
    """Validate overall flow structure."""
    errors: list[ValidationError] = []
    warnings: list[ValidationError] = []

    # Check for isolated nodes (no connections)
    connected_nodes = set()
    for edge in flow_spec.edges:
        connected_nodes.add(edge.source_node_index)
        connected_nodes.add(edge.target_node_index)

    isolated_nodes = []
    for i in range(len(flow_spec.nodes)):
        if i not in connected_nodes:
            isolated_nodes.append(i)

    if isolated_nodes:
        warnings.append(
            ValidationError(
                error_type="semantic",
                severity="warning",
                message=f"Nodes {isolated_nodes} are not connected to the flow",
            )
        )

    # Check for proper flow structure (ChatInput -> ... -> ChatOutput)
    chat_input_indices = [
        i
        for i, node in enumerate(flow_spec.nodes)
        if isinstance(node, ChatInputNodeSpec)
    ]
    chat_output_indices = [
        i
        for i, node in enumerate(flow_spec.nodes)
        if isinstance(node, ChatOutputNodeSpec)
    ]

    if chat_input_indices and chat_output_indices:
        # Check if there's a path from ChatInput to ChatOutput
        if not _has_path_to_output(
            flow_spec, chat_input_indices[0], chat_output_indices[0]
        ):
            errors.append(
                ValidationError(
                    error_type="semantic",
                    severity="error",
                    message="No path from ChatInput to ChatOutput - flow will not work",
                )
            )

    return {"errors": errors, "warnings": warnings}


def _has_path_to_output(
    flow_spec: FlowSpec, start_index: int, output_index: int
) -> bool:
    """Check if there's a path from start node to output node."""
    # Build adjacency list
    graph = {i: [] for i in range(len(flow_spec.nodes))}
    for edge in flow_spec.edges:
        graph[edge.source_node_index].append(edge.target_node_index)

    # BFS to find path
    from collections import deque

    queue = deque([start_index])
    visited = {start_index}

    while queue:
        current = queue.popleft()
        if current == output_index:
            return True

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return False
