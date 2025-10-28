"""Planning Context Creator - prepares context for the planner agent."""

from typing import Any, Dict, List, Tuple

from ..flow_state import FlowSessionState


def create_planning_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    component_catalog: str,
) -> Tuple[str, str]:
    """
    Create planning context with separate system instructions and input context.

    Args:
        conversation_history: List of conversation messages
        current_state: Current flow session state
        component_catalog: Available components catalog

    Returns:
        Tuple of (system_instructions, input_context)
    """
    # System instructions with component catalog
    system_instructions = f"""You are a flow planning expert with access to ALL 291+ Langflow components.

Your task:
1. Understand user requirements carefully
2. Select appropriate components from the FULL catalog (all 291+ components available)
3. Create a Plan with:
   - plan_detail: Detailed description of the flow and rationale
   - component_names: List of EXACT component names from catalog

CRITICAL RULES:
1. ALWAYS include ChatInput (first) and ChatOutput (last)
2. Use EXACT component names from the catalog above (the bold names, NOT the display names in parentheses)
   - Example: "TavilyAISearch", "OpenAIModel", "StructuredOutput"
3. Copy the component name EXACTLY as shown in bold in the catalog
4. Do NOT use descriptive names - use registry names only
5. Select components that best match requirements
6. Consider the full catalog, not just common components
7. If there are errors, focus on fixing them in the plan

## Available Components
{component_catalog}"""

    # Input context with conversation history and examples
    input_parts = []

    # Add conversation summary
    input_parts.append("## Conversation History")
    if conversation_history:
        for msg in conversation_history[-5:]:  # Last 5 messages
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            input_parts.append(f"**{role.title()}**: {content}")
    else:
        input_parts.append("No previous conversation.")

    # Add current state context
    if current_state.plan:
        input_parts.append("\n## Current Plan")
        input_parts.append(f"**Plan Detail**: {current_state.plan.plan_detail}")
        input_parts.append(
            f"**Components**: {', '.join(current_state.plan.component_names)}"
        )

    if current_state.flow_spec:
        input_parts.append("\n## Current Flow")
        input_parts.append(f"**Name**: {current_state.flow_spec.name}")
        input_parts.append(f"**Description**: {current_state.flow_spec.description}")
        input_parts.append(f"**Nodes**: {len(current_state.flow_spec.nodes)}")
        input_parts.append(f"**Edges**: {len(current_state.flow_spec.edges)}")

    if current_state.last_error:
        input_parts.append("\n## Previous Error")
        input_parts.append(f"**Error**: {current_state.last_error}")

    # Add examples
    input_parts.append("\n## Examples")
    input_parts.append("""
Please learn from the examples and create a plan for the User query. Do not deviate from the examples.

### Simple Chatbot:
User: "I want a helpful assistant that can answer questions."
plan_detail: "Simple chatbot that routes input through LanguageModelComponent and outputs to ChatOutput."
component_names: ["Note", "ChatInput", "LanguageModelComponent", "ChatOutput"]

### Market Research Assistant:
User: "A market research tool for investment purposes. It takes a single company name as input, performs a web search to gather key information (company size, industry, financials, recent news, competitors), and uses an LLM to generate a simple summary report with insights, risks, and opportunities."
plan_detail: "Investment-focused market research flow that takes a single company name as input, then Agent has access to TavilySearchComponent to perform web search for company data including size, industry, financials, recent news, and competitors. The Agent output goes to StructuredOutput which uses LanguageModelComponent to structure the information into a schema with insights, risks, and opportunities. The StructuredOutput output goes to ParserComponent for formatting the structured data into a readable report."
component_names: ["Note", "ChatInput", "TavilySearchComponent", "Agent", "StructuredOutput", "LanguageModelComponent", "ParserComponent", "ChatOutput"]

### SaaS Pricing Calculator:
User: "Build a calculator that computes SaaS subscription pricing based on costs and margins."
plan_detail: "Pricing calculator that uses Prompt for input template, CalculatorComponent for math operations, and outputs results."
component_names: ["Note", "Prompt Template", "CalculatorComponent", "Agent", "ChatOutput"]

### Twitter Thread Generator:
User: "Create a flow that generates engaging Twitter threads from structured content."
plan_detail: "Twitter thread generator that takes structured input like Content Guidelines, Output format, Output language, Profile Details, Profile type via TextInput, all the text input are sent to Prompt, Prompt is sent to LanguageModelComponent, and output by ChatOutput."
component_names: ["Note", "ChatInput", "TextInput", "Prompt Template", "LanguageModelComponent", "ChatOutput"]

### Document Q&A System:
User: "Build a flow that answers questions about uploaded documents."
plan_detail: "Some language models can handle pdf directly like openai gpt-4o. File will feed into Prompt, ChatInput will feed into Prompt, Prompt will feed into LanguageModelComponent, LanguageModelComponent will output to ChatOutput. This flow works for both single and multple pdfs as well."
component_names: ["Note", "ChatInput", "File", "Prompt Template", "LanguageModelComponent", "ChatOutput"]

## Rules:
- Use EXACT component names from the catalog.
- List components in logical flow order.
- Include ONLY necessary components (no extras).
""")

    input_context = "\n".join(input_parts)

    return system_instructions, input_context
