"""
Pydantic schemas for structured LLM output when planning Langflow flows.

These schemas define the structure that the LLM should follow when
generating flow specifications.
"""

from typing import Literal, Optional

from pydantic import BaseModel, Field


class PromptNodeSpec(BaseModel):
    """Specification for a Prompt node with custom variables."""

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


class ToolNodeSpec(BaseModel):
    """Specification for a Tool node (Calculator, etc.)."""

    node_type: Literal["calculator"] = "calculator"
    tool_name: Optional[Literal["Calculator"]] = Field(
        default="Calculator",
        description="Name of the tool - currently only Calculator is supported",
    )


class NoteNodeSpec(BaseModel):
    """Specification for a Note/Documentation node."""

    node_type: Literal["note"] = "note"
    content: str = Field(
        description="Markdown content for the note, including title, instructions and helpful information"
    )
    width: Optional[int] = Field(default=324, description="Width of the note in pixels")
    height: Optional[int] = Field(default=600, description="Height of the note in pixels")


class ChatOutputNodeSpec(BaseModel):
    """Specification for a ChatOutput node."""

    node_type: Literal["chat_output"] = "chat_output"


class EdgeSpec(BaseModel):
    """Specification for connecting two nodes."""

    source_node_index: int = Field(
        description="Index of the source node in the nodes list (0-based)"
    )
    target_node_index: int = Field(
        description="Index of the target node in the nodes list (0-based)"
    )
    connection_type: Literal["prompt_to_agent", "tool_to_agent", "agent_to_output"] = Field(
        description="Type of connection: prompt_to_agent (prompt feeds agent input), tool_to_agent (tool available to agent), agent_to_output (agent response to chat output)"
    )


class FlowSpec(BaseModel):
    """Complete specification for a Langflow flow."""

    name: str = Field(description="Name of the flow")
    description: str = Field(description="Brief description of what the flow does")
    tags: Optional[list[str]] = Field(
        default=None,
        description="Tags for categorizing the flow (e.g., 'agents', 'assistants', 'calculator')",
    )
    nodes: list[
        PromptNodeSpec | AgentNodeSpec | ToolNodeSpec | NoteNodeSpec | ChatOutputNodeSpec
    ] = Field(
        description="Ordered list of nodes to create. Typical flow: [Note, Tool(s), Prompt, Agent, ChatOutput]"
    )
    edges: list[EdgeSpec] = Field(
        description="List of connections between nodes, referencing nodes by their index in the nodes list"
    )


class FlowPlanningRequest(BaseModel):
    """Request format for the LLM to plan a flow."""

    user_description: str = Field(
        description="What the user wants the flow to do, in natural language"
    )
    available_tools: list[str] = Field(
        default=["Calculator"],
        description="List of tools currently available to use in flows",
    )
