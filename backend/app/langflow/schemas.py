"""
Pydantic schemas for structured LLM output when planning Langflow flows.

These schemas define the structure that the LLM should follow when
generating flow specifications.
"""

from typing import Any, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class PromptNodeSpec(BaseModel):
    """Specification for a Prompt node with custom variables."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["prompt"] = "prompt"
    template_text: str = Field(
        description="The prompt template with {variable} placeholders for dynamic inputs"
    )
    custom_fields: list[str] = Field(
        description="List of variable names used in the template (extracted from {variable} syntax)"
    )
    field_values: Optional[dict[str, str]] = Field(
        default=None,
        description="Default values for each custom field variable. Can be empty dict if no defaults needed.",
    )


class AgentNodeSpec(BaseModel):
    """Specification for an Agent node."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["agent"] = "agent"
    system_prompt: str = Field(
        description="Detailed instructions for the agent explaining its role, steps to follow, and output format"
    )
    model_name: Optional[str] = Field(
        default="gpt-4.1",
        description="OpenAI model to use (gpt-4o-mini, gpt-4.1, gpt-4o, etc.)",
    )
    temperature: Optional[float] = Field(
        default=0.1, ge=0.0, le=2.0, description="Temperature for model responses"
    )


class OpenAIModelNodeSpec(BaseModel):
    """Specification for an OpenAI Model node (simpler than Agent)."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["openai_model"] = "openai_model"
    system_message: Optional[str] = Field(
        default="",
        description="System message/instructions for the model",
    )
    model_name: Optional[str] = Field(
        default="gpt-4o-mini",
        description="OpenAI model to use (gpt-4o-mini, gpt-4o, gpt-4-turbo, etc.)",
    )
    temperature: Optional[float] = Field(
        default=0.1, ge=0.0, le=2.0, description="Temperature for model responses"
    )


class ToolNodeSpec(BaseModel):
    """Specification for a Tool node (Calculator, etc.)."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["calculator"] = "calculator"
    tool_name: Optional[Literal["Calculator"]] = Field(
        default="Calculator",
        description="Name of the tool - currently only Calculator is supported",
    )


class NoteNodeSpec(BaseModel):
    """Specification for a Note/Documentation node."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["note"] = "note"
    content: str = Field(
        description="Markdown content for the note, including title, instructions and helpful information"
    )
    width: Optional[int] = Field(default=324, description="Width of the note in pixels")
    height: Optional[int] = Field(
        default=600, description="Height of the note in pixels"
    )


class ChatInputNodeSpec(BaseModel):
    """Specification for a ChatInput node."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["chat_input"] = "chat_input"
    input_value: Optional[str] = Field(
        default="", description="Default input text (usually empty for user input)"
    )


class ChatOutputNodeSpec(BaseModel):
    """Specification for a ChatOutput node."""

    model_config = ConfigDict(extra="forbid")

    node_type: Literal["chat_output"] = "chat_output"


class GenericNodeSpec(BaseModel):
    """Generic specification for any Langflow component."""

    model_config = ConfigDict(extra="forbid")

    component_name: str = Field(
        description="Exact component name from registry (e.g., 'OpenAIModel', 'Pinecone', 'WebSearchTool', 'TavilySearchComponent')"
    )
    field_values: dict[str, Any] = Field(
        default_factory=dict,
        description="Field values to set on the component. Keys are field names, values are the field values.",
    )
    tool_mode: bool = Field(
        default=False,
        description="If True, configure this component as a tool (for use with Agent components). Sets tool_mode=true and selected_output='component_as_tool'.",
    )
    selected_output: Optional[str] = Field(
        default=None,
        description="Which output to use from this component (e.g., 'component_as_tool', 'dataframe', 'text_output'). If not specified, uses component's default output.",
    )


class EdgeSpec(BaseModel):
    """Specification for connecting two nodes."""

    model_config = ConfigDict(extra="forbid")

    source_node_index: int = Field(
        description="Index of the source node in the nodes list (0-based)"
    )
    target_node_index: int = Field(
        description="Index of the target node in the nodes list (0-based)"
    )
    source_handle: str = Field(
        description="Output handle from source node (e.g., 'message', 'component_as_tool', 'prompt')"
    )
    target_field: str = Field(
        description="Input field on target node (e.g., 'input_value', 'question', 'document')"
    )


class FlowSpec(BaseModel):
    """Complete specification for a Langflow flow."""

    model_config = ConfigDict(extra="forbid")

    name: str = Field(description="Name of the flow")
    description: str = Field(description="Brief description of what the flow does")
    tags: Optional[list[str]] = Field(
        default=None,
        description="Tags for categorizing the flow (e.g., 'agents', 'assistants', 'calculator')",
    )
    nodes: list[
        ChatInputNodeSpec | NoteNodeSpec | GenericNodeSpec | ChatOutputNodeSpec
    ] = Field(
        description="Ordered list of nodes to create. Use ChatInputNodeSpec for input, ChatOutputNodeSpec for output, NoteNodeSpec for documentation, and GenericNodeSpec for all other components."
    )
    edges: list[EdgeSpec] = Field(
        description="List of connections between nodes, referencing nodes by their index in the nodes list"
    )


class FlowPlanningRequest(BaseModel):
    """Request format for the LLM to plan a flow."""

    model_config = ConfigDict(extra="forbid")

    user_description: str = Field(
        description="What the user wants the flow to do, in natural language"
    )
    available_tools: list[str] = Field(
        default=["Calculator"],
        description="List of tools currently available to use in flows",
    )


class ValidationError(BaseModel):
    """A single validation error or warning."""

    model_config = ConfigDict(extra="forbid")

    error_type: Literal["schema", "semantic", "connection", "best_practice"] = Field(
        description="Category of error: schema (structure), semantic (logic), connection (invalid edges), best_practice (suggestions)"
    )
    severity: Literal["error", "warning"] = Field(
        description="Severity level: error (blocks validation), warning (suggestion for improvement)"
    )
    message: str = Field(description="Human-readable description of the issue")
    node_index: Optional[int] = Field(
        default=None, description="Index of the node with the issue, if applicable"
    )
    suggested_fix: Optional[str] = Field(
        default=None, description="Suggested correction for the issue"
    )


class ValidationResult(BaseModel):
    """Result of flow validation."""

    model_config = ConfigDict(extra="forbid")

    is_valid: bool = Field(
        description="True if flow passes all validation checks (no errors, warnings are OK)"
    )
    errors: list[ValidationError] = Field(
        default_factory=list,
        description="List of error-level issues that prevent the flow from working",
    )
    warnings: list[ValidationError] = Field(
        default_factory=list,
        description="List of warning-level suggestions for improving the flow",
    )


class Plan(BaseModel):
    """High-level plan for flow generation."""

    model_config = ConfigDict(extra="forbid")

    plan_detail: str = Field(
        description="Detailed description of the flow plan and rationale"
    )
    component_names: list[str] = Field(
        description="List of component names that will be used in the flow"
    )


class FlowSessionState(BaseModel):
    """State tracking for a flow building session."""

    model_config = ConfigDict(extra="forbid")

    flow_id: Optional[str] = Field(
        default=None,
        description="Current flow ID in Langflow (None if not created yet)",
    )
    flow_spec: Optional[FlowSpec] = Field(
        default=None, description="Current FlowSpec (None if not generated yet)"
    )
    plan: Optional[Plan] = Field(
        default=None, description="Current Plan (None if not generated yet)"
    )
    conversation_history: list[dict[str, Any]] = Field(
        default_factory=list, description="Conversation history for context"
    )
    validation_attempts: int = Field(
        default=0, description="Number of validation retry attempts"
    )
    last_error: Optional[str] = Field(
        default=None, description="Last error message if validation failed"
    )
