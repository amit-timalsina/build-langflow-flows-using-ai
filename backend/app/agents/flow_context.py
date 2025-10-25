"""Flow Context Creator - prepares detailed context for flow generation."""

from typing import Any, Dict, List

from ..langflow.schemas import Plan
from ..flow_state import FlowSessionState


def create_flow_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    plan: Plan,
    component_schemas: Dict[str, Any],
) -> str:
    """
    Create detailed flow generation context.

    Args:
        conversation_history: List of conversation messages
        current_state: Current flow session state
        plan: The plan to implement
        component_schemas: Detailed schemas for selected components

    Returns:
        Formatted flow context string
    """
    context_parts = []

    # Add conversation context
    context_parts.append("## User Requirements")
    if conversation_history:
        latest_user_msg = None
        for msg in reversed(conversation_history):
            if msg.get("role") == "user":
                latest_user_msg = msg.get("content", "")
                break
        if latest_user_msg:
            context_parts.append(f"**Latest Request**: {latest_user_msg}")

    # Add plan details
    context_parts.append("\n## Plan to Implement")
    context_parts.append(f"**Plan Detail**: {plan.plan_detail}")
    context_parts.append(f"**Components to Use**: {', '.join(plan.component_names)}")

    # Add component schemas
    context_parts.append("\n## Component Schemas")
    for component_name in plan.component_names:
        if component_name in component_schemas:
            schema = component_schemas[component_name]
            context_parts.append(f"### {component_name}")
            context_parts.append(
                f"**Description**: {schema.get('description', 'No description')}"
            )
            context_parts.append(f"**Inputs**: {schema.get('inputs', [])}")
            context_parts.append(f"**Outputs**: {schema.get('outputs', [])}")
            context_parts.append("")

    # Add connection rules
    context_parts.append("## Connection Rules")
    context_parts.append("""
1. **input_to_model**: ChatInput → OpenAIModel (user message to model)
2. **input_to_agent**: ChatInput → Agent (user message to agent)
3. **input_to_prompt**: ChatInput → Prompt (user message to prompt template)
4. **prompt_to_agent**: Prompt → Agent (formatted prompt to agent)
5. **tool_to_agent**: Tool → Agent (makes tool available to agent)
6. **agent_to_output**: Agent → ChatOutput (agent response to output)
7. **model_to_output**: OpenAIModel → ChatOutput (model response to output)
8. **input_to_output**: ChatInput → ChatOutput (simple passthrough)
""")

    # Add flow structure requirements
    context_parts.append("\n## Flow Structure Requirements")
    context_parts.append("""
- MUST start with ChatInput node (index 0)
- MUST end with ChatOutput node (last index)
- Include Note node explaining the flow
- Use appropriate connection types
- Ensure all nodes are connected
- Keep flows simple and functional
""")

    # Add current flow context if updating
    if current_state.flow_spec:
        context_parts.append("\n## Current Flow (for updates)")
        context_parts.append(f"**Name**: {current_state.flow_spec.name}")
        context_parts.append(f"**Description**: {current_state.flow_spec.description}")
        context_parts.append(f"**Current Nodes**: {len(current_state.flow_spec.nodes)}")
        context_parts.append(f"**Current Edges**: {len(current_state.flow_spec.edges)}")

    # Add generation instructions
    context_parts.append("\n## Generation Instructions")
    context_parts.append("""
Create a complete FlowSpec that implements the plan:

1. **Nodes**: Create all necessary nodes in the correct order
   - ChatInput (first)
   - Note (documentation)
   - Processing nodes (OpenAIModel, Agent, Prompt, Tools)
   - ChatOutput (last)

2. **Edges**: Connect nodes using appropriate connection types
   - Ensure data flows from input to output
   - Connect tools to agents that need them
   - Use proper connection types

3. **Configuration**: Set appropriate parameters
   - System prompts for agents
   - Template text for prompts
   - Model settings

4. **Validation**: Ensure the flow will work
   - All nodes connected
   - Path from input to output
   - Required fields filled
""")

    return "\n".join(context_parts)
