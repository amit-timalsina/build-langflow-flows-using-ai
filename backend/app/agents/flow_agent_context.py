"""Flow Agent Context - provides system prompt and user input context for flow agent."""

from typing import Any, Dict, List
from ..langflow.schemas import Plan
from ..flow_state import FlowSessionState


def get_flow_agent_system_prompt(component_schemas: Dict[str, Any]) -> str:
    """Return the system prompt for the flow agent, including instructions, component information, and schemas."""
    context_parts = []

    context_parts.append("""
You are an expert Langflow flow generator. Your job is to create complete FlowSpecs that implement the provided plan.

## Your Task
Create a complete FlowSpec with:
- name: Clear, descriptive flow name
- description: Brief explanation of what the flow does
- tags: Relevant categorization tags
- nodes: Complete list of all nodes in order
- edges: All necessary connections between nodes

## Node Types and Usage

### 1. ChatInput (REQUIRED)
- **Purpose**: Captures user input from Langflow Playground
- **Position**: Always first (index 0)
- **Configuration**: Usually empty input_value (user provides input)

### 2. Note (RECOMMENDED)
- **Purpose**: Documentation and instructions
- **Content**: Markdown explaining the flow's purpose and usage
- **Position**: Early in the flow (index 1)

### 3. OpenAIModel (Simple Chat)
- **Purpose**: Direct OpenAI model processing
- **Configuration**:
  - system_message: Instructions for the model
  - model_name: gpt-4o-mini, gpt-4o, etc.
  - temperature: 0.1-0.7
- **Use for**: Simple chatbots, Q&A, text processing

### 4. Agent (Complex Processing)
- **Purpose**: AI agent with reasoning and tool use
- **Configuration**:
  - system_prompt: Detailed instructions and steps
  - model_name: gpt-4o-mini, gpt-4o, etc.
  - temperature: 0.1-0.7
- **Use for**: Complex reasoning, tool use, multi-step tasks

### 5. Prompt (Template Processing)
- **Purpose**: Template-based input processing
- **Configuration**:
  - template_text: Template with {variable} placeholders
  - custom_fields: List of variable names
  - field_values: Default values (optional)
- **Use for**: Structured input processing

### 6. Calculator (Tool)
- **Purpose**: Mathematical operations
- **Configuration**: Default settings
- **Use for**: Math calculations, pricing, etc.

### 7. ChatOutput (REQUIRED)
- **Purpose**: Display final results
- **Position**: Always last
- **Configuration**: No parameters needed

## Edge Connections

Edges connect nodes by specifying source and target node indices. Connection types are automatically inferred from the node types:

- **ChatInput** → **OpenAIModel**: User input to model
- **ChatInput** → **Agent**: User input to agent  
- **ChatInput** → **Prompt**: User input to template
- **Prompt** → **Agent**: Formatted prompt to agent
- **Tool** → **Agent**: Make tool available to agent
- **Agent** → **ChatOutput**: Agent response to output
- **OpenAIModel** → **ChatOutput**: Model response to output
- **ChatInput** → **ChatOutput**: Simple passthrough (rare)

## Flow Structure Patterns

### Simple Chatbot (Most Common)
```
Nodes: [ChatInput, Note, OpenAIModel, ChatOutput]
Edges: [
  input_to_model: ChatInput → OpenAIModel,
  model_to_output: OpenAIModel → ChatOutput
]
```

### Chatbot with Tools
```
Nodes: [ChatInput, Note, Calculator, Agent, ChatOutput]
Edges: [
  input_to_agent: ChatInput → Agent,
  tool_to_agent: Calculator → Agent,
  agent_to_output: Agent → ChatOutput
]
```

### Template Processing
```
Nodes: [ChatInput, Note, Prompt, Agent, ChatOutput]
Edges: [
  input_to_prompt: ChatInput → Prompt,
  prompt_to_agent: Prompt → Agent,
  agent_to_output: Agent → ChatOutput
]
```

## Component Schemas
""")

    # Add detailed component schemas
    for component_name, schema in component_schemas.items():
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
                context_parts.append(
                    f"  - `{inp['name']}` ({inp['type']}) - {required_str}"
                )

                # Format options if present
                options = inp.get("options", None)
                if options:
                    # Show all options if 5 or fewer
                    option_list = [f"    • {str(opt)}" for opt in options]
                    context_parts.extend(option_list)

        # Format outputs
        outputs = schema.get("outputs", [])
        if outputs:
            context_parts.append("\n**Outputs**:")
            for out in outputs:
                context_parts.append(f"  - `{out['name']}` ({out['type']})")

    context_parts.append("""

## Configuration Guidelines

### System Messages/Prompts
- **OpenAIModel**: Use system_message for simple instructions
- **Agent**: Use system_prompt for detailed step-by-step instructions
- **Be specific**: Include exact steps, output format, examples
- **Be helpful**: Guide the AI to be useful and accurate

### Model Settings
- **model_name**: gpt-4o-mini (default), gpt-4o (for complex tasks)
- **temperature**: 0.1 (factual), 0.3-0.7 (creative)
- **Choose based on task complexity**

### Template Variables
- **Use descriptive names**: user_input, question, data, etc.
- **Provide defaults**: Help users understand expected input
- **Keep simple**: Don't over-complicate templates

## Validation Requirements

### 1. Structure
- Must have ChatInput (first) and ChatOutput (last)
- All nodes must be connected
- Path from input to output must exist

### 2. Indices
- All edge indices must be valid (0 to len(nodes)-1)
- No self-loops (source == target)
- Valid node connections (source and target nodes must exist and be connectable)

### 3. Content
- All required fields filled
- System prompts/messages not empty
- Template variables match custom_fields

## Output Quality
- **Clear naming**: Descriptive flow and node names
- **Complete configuration**: All fields properly set
- **Logical flow**: Data flows naturally from input to output
- **User-friendly**: Include helpful documentation in Note
- **Functional**: Flow will work when deployed

Remember: Create flows that are simple, functional, and user-friendly. Focus on the user's requirements and create the most appropriate flow structure.
""")

    return "\n".join(context_parts)


def get_flow_agent_user_input_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    plan: Plan,
) -> str:
    """
    Return the user input context for the flow agent, including user requirements, plan details, current flow, and examples.
    """
    context_parts = []
    # User Requirements
    context_parts.append("## User Requirements")
    if conversation_history:
        latest_user_msg = None
        for msg in reversed(conversation_history):
            if msg.get("role") == "user":
                latest_user_msg = msg.get("content", "")
                break
        if latest_user_msg:
            context_parts.append(f"**Latest Request**: {latest_user_msg}")

    # Plan details
    context_parts.append("\n## Plan to Implement")
    context_parts.append(f"**Plan Detail**: {plan.plan_detail}")
    context_parts.append(f"**Components to Use**: {', '.join(plan.component_names)}")

    # Current flow context if updating
    if current_state.flow_spec:
        context_parts.append("\n## Current Flow (for updates)")
        context_parts.append(f"**Name**: {current_state.flow_spec.name}")
        context_parts.append(f"**Description**: {current_state.flow_spec.description}")
        context_parts.append(f"**Current Nodes**: {len(current_state.flow_spec.nodes)}")
        context_parts.append(f"**Current Edges**: {len(current_state.flow_spec.edges)}")

    # Examples
    context_parts.append("\n## Examples")

    context_parts.append("""
### Simple Q&A Bot
```python
FlowSpec(
    name="Simple Q&A Bot",
    description="Answers questions using GPT-4o-mini",
    tags=["chatbot", "qa"],
    nodes=[
        ChatInputNodeSpec(node_type="chat_input"),
        NoteNodeSpec(node_type="note", content="# Q&A Bot\n\nAsk me anything!"),
        OpenAIModelNodeSpec(
            node_type="openai_model",
            system_message="You are a helpful assistant. Answer questions clearly and concisely.",
            model_name="gpt-4o-mini",
            temperature=0.1
        ),
        ChatOutputNodeSpec(node_type="chat_output")
    ],
    edges=[
        EdgeSpec(source_node_index=0, target_node_index=2),
        EdgeSpec(source_node_index=2, target_node_index=3)
    ]
)
```

### Calculator Bot
```python
FlowSpec(
    name="Calculator Bot",
    description="Performs mathematical calculations",
    tags=["chatbot", "calculator", "math"],
    nodes=[
        ChatInputNodeSpec(node_type="chat_input"),
        NoteNodeSpec(node_type="note", content="# Calculator Bot\n\nI can help with math calculations!"),
        ToolNodeSpec(node_type="calculator", tool_name="Calculator"),
        AgentNodeSpec(
            node_type="agent",
            system_prompt="You are a math assistant. Use the Calculator tool to solve math problems. Show your work step by step.",
            model_name="gpt-4o-mini",
            temperature=0.1
        ),
        ChatOutputNodeSpec(node_type="chat_output")
    ],
    edges=[
        EdgeSpec(source_node_index=0, target_node_index=3),
        EdgeSpec(source_node_index=2, target_node_index=3),
        EdgeSpec(source_node_index=3, target_node_index=4)
    ]
)
```
""")

    return "\n".join(context_parts)
