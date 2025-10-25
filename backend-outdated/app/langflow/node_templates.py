"""
Node templates for Langflow flow generation.

These templates are extracted from the SaaS Pricing Calculator example
and provide the structure for creating valid Langflow nodes.
"""

import random
import string
from typing import Any


def generate_node_id(node_type: str) -> str:
    """Generate a unique node ID in Langflow format: NodeType-xxxxx."""
    random_suffix = "".join(random.choices(string.ascii_letters + string.digits, k=5))
    return f"{node_type}-{random_suffix}"


class PromptNode:
    """Template for creating Prompt nodes with dynamic variables."""

    @staticmethod
    def create(
        template_text: str,
        custom_fields: list[str] | None = None,
        field_values: dict[str, str] | None = None,
        position: tuple[float, float] = (0, 0),
        node_id: str | None = None,
    ) -> dict[str, Any]:
        """
        Create a Prompt node.

        Args:
            template_text: The prompt template with {variable} placeholders
            custom_fields: List of variable names extracted from the template
            field_values: Default values for the custom fields
            position: (x, y) position on the canvas
            node_id: Optional custom node ID, generates one if not provided
        """
        if node_id is None:
            node_id = generate_node_id("Prompt")

        if custom_fields is None:
            custom_fields = []

        if field_values is None:
            field_values = {}

        # Build template fields for custom variables
        template_fields = {
            "_type": "Component",
            "code": {
                "advanced": True,
                "dynamic": True,
                "fileTypes": [],
                "file_path": "",
                "info": "",
                "list": False,
                "load_from_db": False,
                "multiline": True,
                "name": "code",
                "password": False,
                "placeholder": "",
                "required": True,
                "show": True,
                "title_case": False,
                "type": "code",
                "value": 'from langflow.base.prompts.api_utils import process_prompt_template\nfrom langflow.custom.custom_component.component import Component\nfrom langflow.inputs.inputs import DefaultPromptField\nfrom langflow.io import MessageTextInput, Output, PromptInput\nfrom langflow.schema.message import Message\nfrom langflow.template.utils import update_template_values\n\n\nclass PromptComponent(Component):\n    display_name: str = "Prompt"\n    description: str = "Create a prompt template with dynamic variables."\n    icon = "braces"\n    trace_type = "prompt"\n    name = "Prompt"\n\n    inputs = [\n        PromptInput(name="template", display_name="Template"),\n        MessageTextInput(\n            name="tool_placeholder",\n            display_name="Tool Placeholder",\n            tool_mode=True,\n            advanced=True,\n            info="A placeholder input for tool mode.",\n        ),\n    ]\n\n    outputs = [\n        Output(display_name="Prompt", name="prompt", method="build_prompt"),\n    ]\n\n    async def build_prompt(self) -> Message:\n        prompt = Message.from_template(**self._attributes)\n        self.status = prompt.text\n        return prompt\n\n    def _update_template(self, frontend_node: dict):\n        prompt_template = frontend_node["template"]["template"]["value"]\n        custom_fields = frontend_node["custom_fields"]\n        frontend_node_template = frontend_node["template"]\n        _ = process_prompt_template(\n            template=prompt_template,\n            name="template",\n            custom_fields=custom_fields,\n            frontend_node_template=frontend_node_template,\n        )\n        return frontend_node\n\n    async def update_frontend_node(self, new_frontend_node: dict, current_frontend_node: dict):\n        """This function is called after the code validation is done."""\n        frontend_node = await super().update_frontend_node(new_frontend_node, current_frontend_node)\n        template = frontend_node["template"]["template"]["value"]\n        # Kept it duplicated for backwards compatibility\n        _ = process_prompt_template(\n            template=template,\n            name="template",\n            custom_fields=frontend_node["custom_fields"],\n            frontend_node_template=frontend_node["template"],\n        )\n        # Now that template is updated, we need to grab any values that were set in the current_frontend_node\n        # and update the frontend_node with those values\n        update_template_values(new_template=frontend_node, previous_template=current_frontend_node["template"])\n        return frontend_node\n\n    def _get_fallback_input(self, **kwargs):\n        return DefaultPromptField(**kwargs)\n',
            },
            "template": {
                "_input_type": "PromptInput",
                "advanced": False,
                "display_name": "Template",
                "dynamic": False,
                "info": "",
                "list": False,
                "load_from_db": False,
                "name": "template",
                "placeholder": "",
                "required": False,
                "show": True,
                "title_case": False,
                "tool_mode": False,
                "trace_as_input": True,
                "type": "prompt",
                "value": template_text,
            },
            "tool_placeholder": {
                "_input_type": "MessageTextInput",
                "advanced": True,
                "display_name": "Tool Placeholder",
                "dynamic": False,
                "info": "A placeholder input for tool mode.",
                "input_types": ["Message"],
                "list": False,
                "load_from_db": False,
                "name": "tool_placeholder",
                "placeholder": "",
                "required": False,
                "show": True,
                "title_case": False,
                "tool_mode": True,
                "trace_as_input": True,
                "trace_as_metadata": True,
                "type": "str",
                "value": "",
            },
        }

        # Add custom field templates
        for field_name in custom_fields:
            template_fields[field_name] = {
                "advanced": False,
                "display_name": field_name,
                "dynamic": False,
                "field_type": "str",
                "fileTypes": [],
                "file_path": "",
                "info": "",
                "input_types": ["Message", "Text"],
                "list": False,
                "load_from_db": False,
                "multiline": True,
                "name": field_name,
                "placeholder": "",
                "required": False,
                "show": True,
                "title_case": False,
                "type": "str",
                "value": field_values.get(field_name, ""),
            }

        return {
            "data": {
                "description": "Create a prompt template with dynamic variables.",
                "display_name": "Prompt",
                "id": node_id,
                "node": {
                    "base_classes": ["Message"],
                    "beta": False,
                    "conditional_paths": [],
                    "custom_fields": {"template": custom_fields},
                    "description": "Create a prompt template with dynamic variables.",
                    "display_name": "Prompt",
                    "documentation": "",
                    "edited": False,
                    "field_order": ["template"],
                    "frozen": False,
                    "icon": "braces",
                    "legacy": False,
                    "lf_version": "1.4.2",
                    "metadata": {
                        "code_hash": "3bf0b511e227",
                        "module": "langflow.components.prompts.prompt.PromptComponent",
                    },
                    "output_types": [],
                    "outputs": [
                        {
                            "allows_loop": False,
                            "cache": True,
                            "display_name": "Prompt",
                            "group_outputs": False,
                            "method": "build_prompt",
                            "name": "prompt",
                            "selected": "Message",
                            "tool_mode": True,
                            "types": ["Message"],
                            "value": "__UNDEFINED__",
                        }
                    ],
                    "pinned": False,
                    "template": template_fields,
                    "tool_mode": False,
                },
                "selected_output": "prompt",
                "type": "Prompt",
            },
            "dragging": False,
            "height": 693,
            "id": node_id,
            "measured": {"height": 693, "width": 320},
            "position": {"x": position[0], "y": position[1]},
            "positionAbsolute": {"x": position[0], "y": position[1]},
            "selected": False,
            "type": "genericNode",
            "width": 320,
        }


class CalculatorNode:
    """Template for creating Calculator tool nodes."""

    @staticmethod
    def create(
        position: tuple[float, float] = (0, 0), node_id: str | None = None
    ) -> dict[str, Any]:
        """Create a Calculator component node."""
        if node_id is None:
            node_id = generate_node_id("CalculatorComponent")

        return {
            "data": {
                "id": node_id,
                "node": {
                    "base_classes": ["Data"],
                    "beta": False,
                    "category": "tools",
                    "conditional_paths": [],
                    "custom_fields": {},
                    "description": "Perform basic arithmetic operations on a given expression.",
                    "display_name": "Calculator",
                    "documentation": "",
                    "edited": False,
                    "field_order": ["expression"],
                    "frozen": False,
                    "icon": "calculator",
                    "key": "CalculatorComponent",
                    "legacy": False,
                    "lf_version": "1.4.2",
                    "metadata": {},
                    "minimized": False,
                    "output_types": [],
                    "outputs": [
                        {
                            "types": ["Tool"],
                            "selected": "Tool",
                            "name": "component_as_tool",
                            "hidden": None,
                            "display_name": "Toolset",
                            "method": "to_toolkit",
                            "value": "__UNDEFINED__",
                            "cache": True,
                            "required_inputs": None,
                            "allows_loop": False,
                            "group_outputs": False,
                            "options": None,
                            "tool_mode": True,
                        }
                    ],
                    "pinned": False,
                    "score": 0.001,
                    "template": {
                        "_type": "Component",
                        "expression": {
                            "_input_type": "MessageTextInput",
                            "advanced": False,
                            "display_name": "Expression",
                            "dynamic": False,
                            "info": "The arithmetic expression to evaluate (e.g., '4*4*(33/22)+12-20').",
                            "input_types": ["Message"],
                            "list": False,
                            "list_add_label": "Add More",
                            "load_from_db": False,
                            "name": "expression",
                            "placeholder": "",
                            "required": False,
                            "show": True,
                            "title_case": False,
                            "tool_mode": True,
                            "trace_as_input": True,
                            "trace_as_metadata": True,
                            "type": "str",
                            "value": "",
                        },
                    },
                    "tool_mode": True,
                },
                "selected_output": "component_as_tool",
                "showNode": True,
                "type": "CalculatorComponent",
            },
            "dragging": False,
            "id": node_id,
            "measured": {"height": 218, "width": 320},
            "position": {"x": position[0], "y": position[1]},
            "selected": False,
            "type": "genericNode",
        }


class AgentNode:
    """Template for creating Agent nodes."""

    @staticmethod
    def create(
        system_prompt: str,
        model_name: str = "gpt-4.1",
        temperature: float = 0.1,
        position: tuple[float, float] = (0, 0),
        node_id: str | None = None,
    ) -> dict[str, Any]:
        """Create an Agent node with OpenAI provider."""
        if node_id is None:
            node_id = generate_node_id("Agent")

        return {
            "data": {
                "id": node_id,
                "node": {
                    "base_classes": ["Message"],
                    "beta": False,
                    "category": "agents",
                    "conditional_paths": [],
                    "custom_fields": {},
                    "description": "Define the agent's instructions, then enter a task to complete using tools.",
                    "display_name": "Agent",
                    "documentation": "",
                    "edited": False,
                    "field_order": [
                        "agent_llm",
                        "max_tokens",
                        "model_kwargs",
                        "model_name",
                        "openai_api_base",
                        "api_key",
                        "temperature",
                        "seed",
                        "max_retries",
                        "timeout",
                        "system_prompt",
                        "n_messages",
                        "tools",
                        "input_value",
                        "handle_parsing_errors",
                        "verbose",
                        "max_iterations",
                        "agent_description",
                        "add_current_date_tool",
                    ],
                    "frozen": False,
                    "icon": "bot",
                    "key": "Agent",
                    "legacy": False,
                    "metadata": {},
                    "minimized": False,
                    "output_types": [],
                    "outputs": [
                        {
                            "types": ["Message"],
                            "selected": "Message",
                            "name": "response",
                            "display_name": "Response",
                            "method": "message_response",
                            "value": "__UNDEFINED__",
                            "cache": True,
                            "required_inputs": None,
                            "allows_loop": False,
                            "group_outputs": False,
                            "options": None,
                            "tool_mode": True,
                        }
                    ],
                    "pinned": False,
                    "template": {
                        "_type": "Component",
                        "agent_llm": {
                            "_input_type": "DropdownInput",
                            "advanced": False,
                            "display_name": "Model Provider",
                            "value": "OpenAI",
                            "options": ["Anthropic", "Google Generative AI", "OpenAI"],
                            "type": "str",
                        },
                        "model_name": {
                            "_input_type": "DropdownInput",
                            "advanced": False,
                            "display_name": "Model Name",
                            "value": model_name,
                            "type": "str",
                        },
                        "api_key": {
                            "_input_type": "SecretStrInput",
                            "advanced": False,
                            "display_name": "OpenAI API Key",
                            "value": "OPENAI_API_KEY",
                            "type": "str",
                        },
                        "temperature": {
                            "_input_type": "SliderInput",
                            "advanced": True,
                            "display_name": "Temperature",
                            "value": temperature,
                            "type": "slider",
                        },
                        "system_prompt": {
                            "_input_type": "MultilineInput",
                            "advanced": False,
                            "display_name": "Agent Instructions",
                            "value": system_prompt,
                            "type": "str",
                        },
                        "input_value": {
                            "_input_type": "MessageTextInput",
                            "advanced": False,
                            "display_name": "Input",
                            "input_types": ["Message"],
                            "type": "str",
                            "value": "",
                        },
                        "tools": {
                            "_input_type": "HandleInput",
                            "advanced": False,
                            "display_name": "Tools",
                            "input_types": ["Tool"],
                            "list": True,
                            "type": "other",
                            "value": "",
                        },
                        "add_current_date_tool": {
                            "_input_type": "BoolInput",
                            "advanced": True,
                            "display_name": "Current Date",
                            "value": True,
                            "type": "bool",
                        },
                        "max_iterations": {
                            "_input_type": "IntInput",
                            "advanced": True,
                            "display_name": "Max Iterations",
                            "value": 15,
                            "type": "int",
                        },
                        "verbose": {
                            "_input_type": "BoolInput",
                            "advanced": True,
                            "display_name": "Verbose",
                            "value": True,
                            "type": "bool",
                        },
                    },
                    "tool_mode": False,
                },
                "showNode": True,
                "type": "Agent",
            },
            "dragging": False,
            "id": node_id,
            "measured": {"height": 594, "width": 320},
            "position": {"x": position[0], "y": position[1]},
            "selected": False,
            "type": "genericNode",
        }


class ChatInputNode:
    """Template for creating ChatInput nodes."""

    @staticmethod
    def create(
        input_value: str = "",
        position: tuple[float, float] = (0, 0),
        node_id: str | None = None,
    ) -> dict[str, Any]:
        """Create a ChatInput node for Playground user input."""
        if node_id is None:
            node_id = generate_node_id("ChatInput")

        return {
            "data": {
                "description": "Get chat inputs from the Playground.",
                "display_name": "Chat Input",
                "id": node_id,
                "node": {
                    "base_classes": ["Message"],
                    "beta": False,
                    "conditional_paths": [],
                    "custom_fields": {},
                    "description": "Get chat inputs from the Playground.",
                    "display_name": "Chat Input",
                    "documentation": "https://docs.langflow.org/components-io#chat-input",
                    "edited": False,
                    "field_order": [
                        "input_value",
                        "should_store_message",
                        "sender",
                        "sender_name",
                        "session_id",
                        "files",
                    ],
                    "frozen": False,
                    "icon": "MessagesSquare",
                    "legacy": False,
                    "lf_version": "1.4.2",
                    "metadata": {},
                    "output_types": [],
                    "outputs": [
                        {
                            "allows_loop": False,
                            "cache": True,
                            "display_name": "Chat Message",
                            "group_outputs": False,
                            "method": "message_response",
                            "name": "message",
                            "selected": "Message",
                            "tool_mode": True,
                            "types": ["Message"],
                            "value": "__UNDEFINED__",
                        }
                    ],
                    "pinned": False,
                    "template": {
                        "_type": "Component",
                        "input_value": {
                            "advanced": False,
                            "display_name": "Input Text",
                            "dynamic": False,
                            "info": "Message to be passed as input.",
                            "input_types": [],
                            "list": False,
                            "load_from_db": False,
                            "multiline": True,
                            "name": "input_value",
                            "placeholder": "",
                            "required": False,
                            "show": True,
                            "title_case": False,
                            "trace_as_input": True,
                            "trace_as_metadata": True,
                            "type": "str",
                            "value": input_value,
                        },
                        "should_store_message": {
                            "_input_type": "BoolInput",
                            "advanced": True,
                            "display_name": "Store Messages",
                            "dynamic": False,
                            "info": "Store the message in the history.",
                            "list": False,
                            "name": "should_store_message",
                            "placeholder": "",
                            "required": False,
                            "show": True,
                            "title_case": False,
                            "trace_as_metadata": True,
                            "type": "bool",
                            "value": True,
                        },
                    },
                    "tool_mode": False,
                },
                "selected_output": "message",
                "type": "ChatInput",
            },
            "dragging": False,
            "height": 234,
            "id": node_id,
            "measured": {"height": 234, "width": 320},
            "position": {"x": position[0], "y": position[1]},
            "positionAbsolute": {"x": position[0], "y": position[1]},
            "selected": False,
            "type": "genericNode",
            "width": 320,
        }


class ChatOutputNode:
    """Template for creating ChatOutput nodes."""

    @staticmethod
    def create(
        position: tuple[float, float] = (0, 0), node_id: str | None = None
    ) -> dict[str, Any]:
        """Create a ChatOutput node."""
        if node_id is None:
            node_id = generate_node_id("ChatOutput")

        return {
            "data": {
                "description": "Display a chat message in the Playground.",
                "display_name": "Chat Output",
                "id": node_id,
                "node": {
                    "base_classes": ["Message"],
                    "beta": False,
                    "conditional_paths": [],
                    "custom_fields": {},
                    "description": "Display a chat message in the Playground.",
                    "display_name": "Chat Output",
                    "documentation": "",
                    "edited": False,
                    "field_order": [
                        "input_value",
                        "should_store_message",
                        "sender",
                        "sender_name",
                        "session_id",
                        "data_template",
                        "background_color",
                        "chat_icon",
                        "text_color",
                        "clean_data",
                    ],
                    "frozen": False,
                    "icon": "MessagesSquare",
                    "legacy": False,
                    "lf_version": "1.4.2",
                    "metadata": {},
                    "minimized": True,
                    "output_types": [],
                    "outputs": [
                        {
                            "allows_loop": False,
                            "cache": True,
                            "display_name": "Output Message",
                            "group_outputs": False,
                            "method": "message_response",
                            "name": "message",
                            "selected": "Message",
                            "tool_mode": True,
                            "types": ["Message"],
                            "value": "__UNDEFINED__",
                        }
                    ],
                    "pinned": False,
                    "template": {
                        "_type": "Component",
                        "input_value": {
                            "_input_type": "HandleInput",
                            "advanced": False,
                            "display_name": "Inputs",
                            "input_types": ["Data", "DataFrame", "Message"],
                            "required": True,
                            "type": "other",
                            "value": "",
                        },
                    },
                    "tool_mode": False,
                },
                "type": "ChatOutput",
            },
            "dragging": False,
            "height": 234,
            "id": node_id,
            "measured": {"height": 234, "width": 320},
            "position": {"x": position[0], "y": position[1]},
            "positionAbsolute": {"x": position[0], "y": position[1]},
            "selected": False,
            "type": "genericNode",
            "width": 320,
        }


class NoteNode:
    """Template for creating Note nodes with markdown content."""

    @staticmethod
    def create(
        description: str,
        position: tuple[float, float] = (0, 0),
        size: tuple[int, int] = (324, 800),
        node_id: str | None = None,
    ) -> dict[str, Any]:
        """Create a Note node with markdown content."""
        if node_id is None:
            node_id = generate_node_id("note")

        return {
            "data": {
                "id": node_id,
                "node": {
                    "description": description,
                    "display_name": "",
                    "documentation": "",
                    "template": {},
                },
                "type": "note",
            },
            "dragging": False,
            "height": size[1],
            "id": node_id,
            "measured": {"height": size[1], "width": size[0]},
            "position": {"x": position[0], "y": position[1]},
            "positionAbsolute": {"x": position[0], "y": position[1]},
            "resizing": False,
            "selected": False,
            "style": {"height": size[1], "width": size[0]},
            "type": "noteNode",
            "width": size[0],
        }
