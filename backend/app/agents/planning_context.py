"""Planning Context Creator - prepares context for the planner agent."""

from typing import Any, Dict, List

from ..flow_state import FlowSessionState


def create_planning_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    component_catalog: str,
) -> str:
    """
    Create planning context from conversation history and current state.

    Args:
        conversation_history: List of conversation messages
        current_state: Current flow session state
        component_catalog: Available components catalog

    Returns:
        Formatted planning context string
    """
    context_parts = []

    # Add conversation summary
    context_parts.append("## Conversation History")
    if conversation_history:
        for msg in conversation_history[-5:]:  # Last 5 messages
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            context_parts.append(f"**{role.title()}**: {content}")
    else:
        context_parts.append("No previous conversation.")

    # Add current state context
    if current_state.plan:
        context_parts.append("\n## Current Plan")
        context_parts.append(f"**Plan Detail**: {current_state.plan.plan_detail}")
        context_parts.append(
            f"**Components**: {', '.join(current_state.plan.component_names)}"
        )

    if current_state.flow_spec:
        context_parts.append("\n## Current Flow")
        context_parts.append(f"**Name**: {current_state.flow_spec.name}")
        context_parts.append(f"**Description**: {current_state.flow_spec.description}")
        context_parts.append(f"**Nodes**: {len(current_state.flow_spec.nodes)}")
        context_parts.append(f"**Edges**: {len(current_state.flow_spec.edges)}")

    if current_state.last_error:
        context_parts.append("\n## Previous Error")
        context_parts.append(f"**Error**: {current_state.last_error}")

    # Add component catalog
    context_parts.append("\n## Available Components")
    context_parts.append(component_catalog)

    # Add planning instructions
    context_parts.append("\n## Planning Instructions")
    context_parts.append("""
You are a flow planning expert. Analyze the user's requirements and create a high-level plan.

Your task:
1. Understand what the user wants to build
2. Select appropriate components from the catalog
3. Create a Plan with:
   - plan_detail: Detailed description of the flow and rationale
   - component_names: List of component names to use

Guidelines:
- Always include ChatInput and ChatOutput for playground compatibility
- Choose the simplest components that meet requirements
- Consider the user's previous requests and any refinements
- If there are errors, focus on fixing them in the plan
""")

    return "\n".join(context_parts)
