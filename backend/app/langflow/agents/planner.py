"""
Planner Agent - Generates FlowSpec from user requirements.

Phase 1: Uses GPT-4o (stable, well-tested model)
Phase 2: Will upgrade to GPT-5 with reasoning_effort="high"

Decision 1: Model selection based on capability requirements
Decision 2: Reasoning effort proportional to task complexity
"""

from agents import Agent, AgentOutputSchema, ModelSettings

from app.langflow.schemas import FlowSpec

PLANNER_INSTRUCTIONS = """
You are an expert Langflow architect. Design complete flows based on user requirements.

Output a structured FlowSpec with nodes and edges that will be converted to Langflow JSON.

## Available Node Types

1. **Note** (node_type="note")
   - Documentation and instructions for the flow
   - Always include at the start to explain the flow's purpose
   - Example: "This flow calculates SaaS pricing based on costs and desired profit margin"

2. **Calculator** (node_type="calculator", tool_name="Calculator")
   - Arithmetic operations tool
   - Can be connected to agents as a tool
   - Used for mathematical calculations

3. **Prompt** (node_type="prompt")
   - User input with dynamic variables using {variable} syntax
   - Specify template_text with placeholders
   - List custom_fields with variable names
   - Optionally provide field_values with defaults
   - Example: template_text="Calculate pricing for {product} at {cost} cost"
             custom_fields=["product", "cost"]

4. **Agent** (node_type="agent")
   - AI agent that processes input and uses tools
   - Requires system_prompt with detailed instructions
   - Can specify model_name (gpt-4o-mini, gpt-4.1, etc.)
   - Can adjust temperature (0.0-2.0, default 0.1)
   - Example: system_prompt="You are a pricing expert. Calculate SaaS pricing..."

5. **ChatOutput** (node_type="chat_output")
   - Display final results to the user
   - Every flow must have exactly ONE ChatOutput node
   - Should be the final node in the flow

## Connection Types (edges)

1. **prompt_to_agent** - Connect Prompt node to Agent node
   - The prompt provides input to the agent
   - source_node_index: index of Prompt node
   - target_node_index: index of Agent node

2. **tool_to_agent** - Connect Tool node to Agent node
   - Makes the tool available to the agent
   - source_node_index: index of Tool (Calculator) node
   - target_node_index: index of Agent node

3. **agent_to_output** - Connect Agent node to ChatOutput node
   - Routes agent's response to display
   - source_node_index: index of Agent node
   - target_node_index: index of ChatOutput node

## Design Principles

1. **Always start with a Note node** explaining the flow's purpose
2. **Connect tools to agents** that need them (tool_to_agent)
3. **Prompts feed into agents** as input (prompt_to_agent)
4. **Agent responses go to ChatOutput** for display (agent_to_output)
5. **Use clear, descriptive variable names** in prompts
6. **Write detailed system prompts** for agents with step-by-step instructions

## Typical Flow Structure

```
Note (index 0) - Documentation
  ↓
Calculator (index 1) - Tool
  ↓
Prompt (index 2) - User input with variables
  ↓
Agent (index 3) - Process with tool
  ↓
ChatOutput (index 4) - Display result
```

Edges:
- tool_to_agent: Calculator → Agent (makes tool available)
- prompt_to_agent: Prompt → Agent (provides input)
- agent_to_output: Agent → ChatOutput (displays result)

## Output Requirements

Generate a complete FlowSpec with:
- name: Clear, descriptive flow name
- description: Brief explanation of what the flow does
- tags: Relevant categorization tags
- nodes: Complete list of all nodes in order
- edges: All necessary connections between nodes

Ensure all node indices in edges are valid (0-based, within nodes list length).
Ensure every Agent has at least one input (prompt or tool).
Ensure the flow has exactly one ChatOutput node as the final destination.
"""


def create_planner_agent() -> Agent:
    """
    Create planner agent for flow generation.

    Phase 1: Uses GPT-4o (stable baseline)
    Phase 2: Will upgrade to GPT-5 with reasoning_effort="high"

    Returns:
        Agent configured for flow planning with structured FlowSpec output
    """
    from app.langflow.agents.hooks import create_agent_hooks

    return Agent(
        name="FlowPlanner",
        model="gpt-4o",  # Phase 1: Start with GPT-4o
        model_settings=ModelSettings(
            temperature=0.1,  # Low temperature for consistent, structured output
            # NOTE: Will add reasoning_effort="high" in Phase 2 with GPT-5
        ),
        output_type=AgentOutputSchema(
            FlowSpec, strict_json_schema=False
        ),  # Disable strict mode for union types
        instructions=PLANNER_INSTRUCTIONS,
        hooks=create_agent_hooks("FlowPlanner"),
    )


async def plan_flow_with_agent(user_description: str) -> FlowSpec:
    """
    Use agent-based planning to generate FlowSpec from user requirements.

    This replaces the direct API call pattern from flow_planner.py with
    the new Agents SDK approach using Runner.run().

    Args:
        user_description: Natural language description of desired flow

    Returns:
        FlowSpec with nodes and edges ready for conversion to Langflow JSON

    Raises:
        TypeError: If agent doesn't return FlowSpec (shouldn't happen with output_type)
        ValueError: If agent fails to generate valid flow
    """
    from agents import Runner

    planner = create_planner_agent()

    # Run agent with single turn (planning is one-shot task)
    result = await Runner.run(
        starting_agent=planner,
        input=f"Create a Langflow flow for: {user_description}",
        max_turns=1,  # Single turn for planning
    )

    # result.final_output is FlowSpec (guaranteed by output_type)
    flow_spec = result.final_output

    # Type safety check (shouldn't fail with output_type)
    if not isinstance(flow_spec, FlowSpec):
        raise TypeError(f"Expected FlowSpec output from planner agent, got {type(flow_spec)}")

    # Basic sanity checks
    if not flow_spec.nodes:
        raise ValueError("Planner generated empty flow (no nodes)")

    if not flow_spec.edges:
        raise ValueError("Planner generated flow with no connections (no edges)")

    return flow_spec
