"""
Flow planner that uses LLM to generate complete flow specifications.

This module takes user requirements and uses OpenAI's structured outputs
to generate a complete FlowSpec with all nodes, edges, and configurations.
"""

from openai import AsyncOpenAI

from .schemas import FlowSpec


def get_openai_client() -> AsyncOpenAI:
    """Get OpenAI client (lazy initialization to allow env vars to load first)."""
    return AsyncOpenAI()


FLOW_PLANNER_SYSTEM_PROMPT = """You are an expert at designing Langflow flows. Your job is to analyze user requirements and create a complete flow specification.

## Available Node Types:

1. **Prompt Node**: Creates a prompt template with dynamic variables
   - Use {variable_name} syntax for variables
   - List all variables in custom_fields
   - Provide default values in field_values

2. **Agent Node**: An AI agent that can use tools and follow instructions
   - Write clear, step-by-step system_prompt
   - Specify calculation steps if needed
   - Tell agent which tools to use

3. **Tool Nodes**:
   - **Calculator**: For arithmetic operations
   - Use when calculations are needed

4. **Note Node**: Documentation/instructions for users
   - Write helpful markdown content
   - Explain what the flow does
   - Include usage instructions

5. **ChatOutput Node**: Displays the final output
   - Always include as the last node
   - Receives output from Agent

## Connection Rules:

1. **prompt_to_agent**: Connects Prompt output to Agent input
   - Source: Prompt node
   - Target: Agent node
   - The agent receives the formatted prompt

2. **tool_to_agent**: Makes a tool available to the agent
   - Source: Tool node (Calculator, etc.)
   - Target: Agent node
   - Agent can call this tool during execution

3. **agent_to_output**: Sends agent's response to output
   - Source: Agent node
   - Target: ChatOutput node
   - Displays the agent's final answer

## Typical Flow Structure:

```
[Note] -> [Tool(s)] -> [Prompt] -> [Agent] -> [ChatOutput]
           ↓____________↑
```

1. Note (index 0): User documentation
2. Tool(s) (index 1+): Calculator, etc.
3. Prompt (index N-2): User input with variables
4. Agent (index N-1): Processes with tools
5. ChatOutput (index N): Final output

## Best Practices:

1. **Always include a Note** explaining the flow
2. **Use Calculator tool** for any arithmetic operations
3. **Write detailed agent instructions** with clear steps
4. **Create meaningful prompt templates** with appropriate variables
5. **Use descriptive variable names** (e.g., monthly_cost, not cost1)
6. **Set reasonable defaults** for all variables
7. **Include all necessary edges** to connect the flow properly

## Examples:

### SaaS Pricing Calculator:
- Note: Instructions for using the calculator
- Calculator tool: For arithmetic
- Prompt: Template with cost variables
- Agent: Calculates pricing with step-by-step instructions
- ChatOutput: Displays result
- Edges: Calculator->Agent, Prompt->Agent, Agent->Output

### Simple Q&A Bot:
- Note: How to use the bot
- Prompt: Question template
- Agent: Answers questions
- ChatOutput: Displays answer
- Edges: Prompt->Agent, Agent->Output

Now analyze the user's request and generate a complete, functional flow specification."""


async def plan_flow(user_description: str) -> FlowSpec:
    """
    Use LLM to plan a complete Langflow flow based on user description.

    Args:
        user_description: What the user wants the flow to do

    Returns:
        FlowSpec with all nodes, edges, and configurations
    """
    client = get_openai_client()

    messages = [
        {"role": "system", "content": FLOW_PLANNER_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"Create a Langflow flow for: {user_description}",
        },
    ]

    response = await client.beta.chat.completions.parse(
        model="gpt-4o",
        messages=messages,
        response_format=FlowSpec,
        temperature=0.7,
    )

    flow_spec = response.choices[0].message.parsed
    if flow_spec is None:
        raise ValueError("Failed to parse flow specification from LLM response")

    return flow_spec
