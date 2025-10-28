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

    # Add detailed component schemas (inputs/outputs for selected components)
    context_parts.append("\n## Component Schemas")
    for component_name in plan.component_names:
        if component_name in component_schemas:
            schema = component_schemas[component_name]
            context_parts.append(f"\n### {component_name}")
            context_parts.append(
                f"**Description**: {schema.get('description', 'No description')}"
            )

            # Format inputs
            inputs = schema.get("inputs", [])
            if inputs:
                context_parts.append("**Inputs**:")
                for inp in inputs:
                    required_str = "REQUIRED" if inp.get("required") else "optional"
                    option_str = ""
                    options = inp.get("options", None)
                    if options:
                        option_str = (
                            f" Options: [{', '.join(str(opt) for opt in options)}]"
                        )
                    context_parts.append(
                        f"  - `{inp['name']}` ({inp['type']}) - {required_str}{option_str}"
                    )

            # Format outputs
            outputs = schema.get("outputs", [])
            if outputs:
                context_parts.append("\n**Outputs**:")
                for out in outputs:
                    context_parts.append(f"  - `{out['name']}` ({out['type']})")

    # Add connection rules (now automatic)
    context_parts.append("\n## Connection Rules")
    context_parts.append("""
Connections between nodes are AUTOMATIC - you only need to specify source and target node indices.
The system will automatically find compatible connections based on component types and their inputs/outputs.

Simply create edges with:
- source_node_index: Index of source node
- target_node_index: Index of target node
- connection_type: (optional) Leave empty for automatic inference

The system will match compatible outputs from source to inputs of target.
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

    # Add generation instructions (optimized for token efficiency)
    context_parts.append("\n## Instructions")

    instructions = (
        """
Generate FlowSpec implementing the plan. ONLY use: """
        + str(plan.component_names)
        + """

**Node Types:**
- ChatInputNodeSpec: First node, node_type="chat_input"
- ChatOutputNodeSpec: Last node, node_type="chat_output"  
- NoteNodeSpec: Documentation, node_type="note", content="text"
- GenericNodeSpec: All other components
  - component_name: Exact name from plan
  - field_values: {field: value} dict
  - tool_mode: true ONLY for tools used BY Agent (e.g., TavilySearchComponent, Calculator)
  - selected_output: ONLY set for tools (use "component_as_tool"). Leave null/empty for all other components (Agent, LanguageModelComponent, StructuredOutput, Parser, etc.)

**Critical Patterns:**
1. Agent+Tool: Tool node with tool_mode=true → Agent.tools edge
2. LLM→StructuredOutput: LanguageModelComponent → StructuredOutput.llm (NOT input_value)
3. Parser: Use "ParserComponent" (not ParseData)

**Edge Format:**
{source_node_index: N, target_node_index: M, connection_type: null}

Automatic edge routing will handle: ChatInput→Agent.input_value, Tool→Agent.tools, Agent→StructuredOutput.input_value, LLM→StructuredOutput.llm, StructuredOutput→Parser.input_data, Parser→ChatOutput.input_value
"""
    )
    context_parts.append(instructions)

    return "\n".join(context_parts)
