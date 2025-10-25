"""
Planner Agent - Generates FlowSpec from user requirements.

Phase 1: Uses GPT-4o (stable, well-tested model)
Phase 2: Will upgrade to GPT-5 with reasoning_effort="high"

Decision 1: Model selection based on capability requirements
Decision 2: Reasoning effort proportional to task complexity
"""

import logging as logger

from agents import Agent, AgentOutputSchema, ModelSettings
from dotenv import load_dotenv
from openai.types.shared import Reasoning

from app.langflow.node_library.catalog import generate_component_catalog
from app.langflow.schemas import FlowSpec

# Global registry instance (initialized on first use)
_component_registry = None
# Load environment variables
load_dotenv()


async def get_component_registry():
    """Get or initialize the component registry."""
    global _component_registry
    if _component_registry is None:
        from app.langflow.node_library import ComponentRegistry

        _component_registry = ComponentRegistry()
        await _component_registry.initialize(
            langflow_url="http://localhost:7860", use_cache=True, force_refresh=False
        )
    return _component_registry


def get_planner_instructions_with_components(component_catalog: str) -> str:
    """Generate planner instructions with full component catalog."""
    return f"""\
You are an expert Langflow architect. Design complete flows based on user requirements.

Output a structured FlowSpec with nodes and edges that will be converted to Langflow JSON.

{component_catalog}

## Connection Types (edges)

1. **input_to_model** - Connect ChatInput to OpenAIModel node
   - User input goes to the model
   - source_node_index: index of ChatInput node
   - target_node_index: index of OpenAIModel node

2. **input_to_agent** - Connect ChatInput to Agent node directly
   - User input goes straight to the agent
   - source_node_index: index of ChatInput node
   - target_node_index: index of Agent node

3. **input_to_prompt** - Connect ChatInput to Prompt node
   - User input populates prompt template variables
   - source_node_index: index of ChatInput node
   - target_node_index: index of Prompt node

4. **prompt_to_agent** - Connect Prompt node to Agent node
   - The prompt provides input to the agent
   - source_node_index: index of Prompt node
   - target_node_index: index of Agent node

4. **prompt_to_agent** - Connect Prompt node to Agent node
   - The prompt provides input to the agent
   - source_node_index: index of Prompt node
   - target_node_index: index of Agent node

5. **tool_to_agent** - Connect Tool node to Agent node
   - Makes the tool available to the agent
   - source_node_index: index of Tool (Calculator) node
   - target_node_index: index of Agent node

6. **model_to_output** - Connect OpenAIModel node to ChatOutput node
   - Routes model's response to display
   - source_node_index: index of OpenAIModel node
   - target_node_index: index of ChatOutput node

7. **agent_to_output** - Connect Agent node to ChatOutput node
   - Routes agent's response to display
   - source_node_index: index of Agent node
   - target_node_index: index of ChatOutput node

8. **input_to_output** - Connect ChatInput directly to ChatOutput
   - Simple passthrough (rare, mostly for testing)
   - source_node_index: index of ChatInput node
   - target_node_index: index of ChatOutput node

## Design Principles

1. **Always start with ChatInput** for Playground compatibility
2. **Include a Note node** explaining the flow's purpose
3. **Connect ChatInput directly to Agent** for user input (use input_to_agent)
4. **Use Agent's system_prompt field** for instructions (don't create separate Prompt node for simple flows)
5. **Connect tools to agents** that need them (tool_to_agent)
6. **Agent responses go to ChatOutput** for display (agent_to_output)
7. **Keep flows simple** - avoid unnecessary intermediate nodes

## Typical Flow Structures

### Simple Chatbot with OpenAIModel (MOST RECOMMENDED)
```
Note (index 0) - Documentation
ChatInput (index 1) - User input from Playground  
OpenAIModel (index 2) - Process input (use system_message for instructions)
ChatOutput (index 3) - Display result
```

Edges:
- input_to_model: ChatInput → OpenAIModel (user message)
- model_to_output: OpenAIModel → ChatOutput (response)

### Simple Chatbot with Agent (for tool use)
```
Note (index 0) - Documentation
ChatInput (index 1) - User input from Playground  
Agent (index 2) - Process input (use system_prompt field for instructions)
ChatOutput (index 3) - Display result
```

Edges:
- input_to_agent: ChatInput → Agent (user message)
- agent_to_output: Agent → ChatOutput (response)

### Chatbot with Tools
```
Note (index 0) - Documentation
ChatInput (index 1) - User input
Calculator (index 2) - Tool
Agent (index 3) - Process with tool (system_prompt has instructions)
ChatOutput (index 4) - Display result
```

Edges:
- input_to_agent: ChatInput → Agent (user message)
- tool_to_agent: Calculator → Agent (makes tool available)
- agent_to_output: Agent → ChatOutput (response)

## Output Requirements

Generate a complete FlowSpec with:
- name: Clear, descriptive flow name
- description: Brief explanation of what the flow does
- tags: Relevant categorization tags
- nodes: Complete list of all nodes in order
- edges: All necessary connections between nodes

**IMPORTANT FOR SIMPLE CHATBOTS:**
- USE OpenAIModel (node_type="openai_model") for simple chatbots
- Put instructions in OpenAIModel's system_message field
- Pattern: ChatInput → OpenAIModel → ChatOutput (3 nodes + 1 Note = 4 nodes total)
- Use input_to_model and model_to_output connection types
- Only use Agent if you need tools or complex multi-step reasoning

Ensure all node indices in edges are valid (0-based, within nodes list length).
Ensure every OpenAIModel/Agent has instructions in system_message/system_prompt field.
Ensure the flow has exactly one ChatOutput node as the final destination.
"""


# Legacy hardcoded instructions (kept for backward compatibility)
PLANNER_INSTRUCTIONS = """
You are an expert Langflow architect. Design complete flows based on user requirements.

Output a structured FlowSpec with nodes and edges that will be converted to Langflow JSON.

## Available Node Types

1. **ChatInput** (node_type="chat_input") **[REQUIRED FOR PLAYGROUND]**
   - Captures user input from the Langflow Playground
   - MUST be the first node in most flows
   - Connects to Prompt or Agent nodes
   - Example: Every interactive chatbot needs this to receive user messages

2. **Note** (node_type="note")
   - Documentation and instructions for the flow
   - Should be included to explain the flow's purpose
   - Example: "This flow calculates SaaS pricing based on costs and desired profit margin"

3. **Calculator** (node_type="calculator", tool_name="Calculator")
   - Arithmetic operations tool
   - Can be connected to agents as a tool
   - Used for mathematical calculations

4. **Prompt** (node_type="prompt")
4. **Prompt** (node_type="prompt")
   - User input with dynamic variables using {variable} syntax
   - Specify template_text with placeholders
   - List custom_fields with variable names
   - Optionally provide field_values with defaults
   - Example: template_text="Calculate pricing for {product} at {cost} cost"
             custom_fields=["product", "cost"]

5. **Agent** (node_type="agent")
   - AI agent that processes input and uses tools
   - Requires system_prompt with detailed instructions
   - Can specify model_name (gpt-4o-mini, gpt-4.1, etc.)
   - Can adjust temperature (0.0-2.0, default 0.1)
   - Example: system_prompt="You are a pricing expert. Calculate SaaS pricing..."

5.5 **OpenAIModel** (node_type="openai_model") **[RECOMMENDED FOR SIMPLE CHAT]**
   - Simpler than Agent - just an OpenAI language model
   - Use system_message for instructions (not system_prompt)
   - Specify model_name (gpt-4o-mini, gpt-4o, gpt-4-turbo, etc.)
   - Can adjust temperature (0.0-2.0, default 0.1)
   - Ideal for simple chatbots that don't need tools
   - Example: system_message="You are a friendly assistant"

6. **ChatOutput** (node_type="chat_output")
   - Display final results to the user
   - Every flow must have exactly ONE ChatOutput node
   - Should be the final node in the flow

## Connection Types (edges)

1. **input_to_model** - Connect ChatInput to OpenAIModel node
   - User input goes to the model
   - source_node_index: index of ChatInput node
   - target_node_index: index of OpenAIModel node

2. **input_to_agent** - Connect ChatInput to Agent node directly
   - User input goes straight to the agent
   - source_node_index: index of ChatInput node
   - target_node_index: index of Agent node

3. **input_to_prompt** - Connect ChatInput to Prompt node
   - User input populates prompt template variables
   - source_node_index: index of ChatInput node
   - target_node_index: index of Prompt node

4. **prompt_to_agent** - Connect Prompt node to Agent node
   - The prompt provides input to the agent
   - source_node_index: index of Prompt node
   - target_node_index: index of Agent node

4. **prompt_to_agent** - Connect Prompt node to Agent node
   - The prompt provides input to the agent
   - source_node_index: index of Prompt node
   - target_node_index: index of Agent node

5. **tool_to_agent** - Connect Tool node to Agent node
   - Makes the tool available to the agent
   - source_node_index: index of Tool (Calculator) node
   - target_node_index: index of Agent node

6. **model_to_output** - Connect OpenAIModel node to ChatOutput node
   - Routes model's response to display
   - source_node_index: index of OpenAIModel node
   - target_node_index: index of ChatOutput node

7. **agent_to_output** - Connect Agent node to ChatOutput node
   - Routes agent's response to display
   - source_node_index: index of Agent node
   - target_node_index: index of ChatOutput node

8. **input_to_output** - Connect ChatInput directly to ChatOutput
   - Simple passthrough (rare, mostly for testing)
   - source_node_index: index of ChatInput node
   - target_node_index: index of ChatOutput node

## Design Principles

1. **Always start with ChatInput** for Playground compatibility
2. **Include a Note node** explaining the flow's purpose
3. **Connect ChatInput directly to Agent** for user input (use input_to_agent)
4. **Use Agent's system_prompt field** for instructions (don't create separate Prompt node for simple flows)
5. **Connect tools to agents** that need them (tool_to_agent)
6. **Agent responses go to ChatOutput** for display (agent_to_output)
7. **Keep flows simple** - avoid unnecessary intermediate nodes

## Typical Flow Structures

### Simple Chatbot with OpenAIModel (MOST RECOMMENDED)
```
Note (index 0) - Documentation
ChatInput (index 1) - User input from Playground  
OpenAIModel (index 2) - Process input (use system_message for instructions)
ChatOutput (index 3) - Display result
```

Edges:
- input_to_model: ChatInput → OpenAIModel (user message)
- model_to_output: OpenAIModel → ChatOutput (response)

### Simple Chatbot with Agent (for tool use)
```
Note (index 0) - Documentation
ChatInput (index 1) - User input from Playground  
Agent (index 2) - Process input (use system_prompt field for instructions)
ChatOutput (index 3) - Display result
```

Edges:
- input_to_agent: ChatInput → Agent (user message)
- agent_to_output: Agent → ChatOutput (response)

### Chatbot with Tools
```
Note (index 0) - Documentation
ChatInput (index 1) - User input
Calculator (index 2) - Tool
Agent (index 3) - Process with tool (system_prompt has instructions)
ChatOutput (index 4) - Display result
```

Edges:
- input_to_agent: ChatInput → Agent (user message)
- tool_to_agent: Calculator → Agent (makes tool available)
- agent_to_output: Agent → ChatOutput (response)

## Output Requirements

Generate a complete FlowSpec with:
- name: Clear, descriptive flow name
- description: Brief explanation of what the flow does
- tags: Relevant categorization tags
- nodes: Complete list of all nodes in order
- edges: All necessary connections between nodes

**IMPORTANT FOR SIMPLE CHATBOTS:**
- USE OpenAIModel (node_type="openai_model") for simple chatbots
- Put instructions in OpenAIModel's system_message field
- Pattern: ChatInput → OpenAIModel → ChatOutput (3 nodes + 1 Note = 4 nodes total)
- Use input_to_model and model_to_output connection types
- Only use Agent if you need tools or complex multi-step reasoning

Ensure all node indices in edges are valid (0-based, within nodes list length).
Ensure every OpenAIModel/Agent has instructions in system_message/system_prompt field.
Ensure the flow has exactly one ChatOutput node as the final destination.
"""


def create_planner_agent(use_full_catalog: bool = True) -> Agent:
    """
    Create planner agent for flow generation.
    Args:
        use_full_catalog: If True, uses full component catalog from registry.
                         If False, uses legacy hardcoded instructions.

    Returns:
        Agent configured for flow planning with structured FlowSpec output
    """
    from app.langflow.agents.hooks import create_agent_hooks

    # Determine which instructions to use
    instructions = PLANNER_INSTRUCTIONS  # Default to legacy

    # Note: Full catalog will be loaded asynchronously in plan_flow_with_agent
    # This function just sets up the agent structure

    return Agent(
        name="FlowPlanner",
        model="gpt-5",
        model_settings=ModelSettings(reasoning=Reasoning(effort="medium", summary="auto")),
        output_type=AgentOutputSchema(
            FlowSpec, strict_json_schema=False
        ),  # Disable strict mode for union types
        instructions=instructions,  # Will be updated dynamically
        hooks=create_agent_hooks("FlowPlanner"),
    )


async def plan_flow_with_agent(user_description: str, use_full_catalog: bool = True) -> FlowSpec:
    """
    Use agent-based planning to generate FlowSpec from user requirements.

    This replaces the direct API call pattern from flow_planner.py with
    the new Agents SDK approach using Runner.run().

    Args:
        user_description: Natural language description of desired flow
        use_full_catalog: If True, uses all 291 components from Langflow.
                         If False, uses legacy 5 hardcoded types.

    Returns:
        FlowSpec with nodes and edges ready for conversion to Langflow JSON

    Raises:
        TypeError: If agent doesn't return FlowSpec (shouldn't happen with output_type)
        ValueError: If agent fails to generate valid flow
    """
    from agents import Runner

    from app.langflow.node_library import generate_essential_catalog

    # Create planner agent
    planner = create_planner_agent(use_full_catalog=use_full_catalog)

    # If using full catalog, load component registry and update instructions
    if use_full_catalog:
        try:
            registry = await get_component_registry()
            entire_catalog = generate_component_catalog(
                registry=registry,
                categories=None,
                max_components_per_category=100,
                include_inputs_outputs=True,
            )
            # write entire_catalog to a md file
            with open("entire_catalog.md", "w") as f:
                f.write(entire_catalog)
            catalog = generate_essential_catalog(registry)

            # Update agent instructions with component catalog
            planner.instructions = get_planner_instructions_with_components(catalog)

            print(f"✅ Loaded {len(registry.components)} components from Langflow")
            print(f"📋 Using essential catalog with {len(registry.by_category)} categories")
        except Exception as e:
            logger.exception("Failed to load component catalog for planner agent")
            print(f"⚠️ Failed to load component catalog: {e}")
            print("⚠️ Falling back to legacy hardcoded instructions")
            planner.instructions = PLANNER_INSTRUCTIONS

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
