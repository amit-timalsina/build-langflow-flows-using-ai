"""
Component metadata schemas for node library.

Defines data models for Langflow component metadata including inputs, outputs,
and full component specifications.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional


class ComponentCategory(Enum):
    """Major component categories from Langflow"""

    # AI Model Providers
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    MISTRAL = "mistral"
    COHERE = "cohere"
    GROQ = "groq"
    OLLAMA = "ollama"
    HUGGINGFACE = "huggingface"
    AZURE = "azure"

    # Vector Stores
    PINECONE = "pinecone"
    CHROMA = "chroma"
    QDRANT = "qdrant"
    WEAVIATE = "weaviate"
    FAISS = "faiss"
    MILVUS = "milvus"

    # Data Processing
    DATA = "data"
    DOCUMENTLOADERS = "documentloaders"
    TEXTSPLITTERS = "textsplitters"
    PROCESSING = "processing"

    # Embeddings
    EMBEDDINGS = "embeddings"

    # Search & Retrieval
    TAVILY = "tavily"
    SERPAPI = "serpapi"
    DUCKDUCKGO = "duckduckgo"
    WIKIPEDIA = "wikipedia"

    # Agents & Tools
    AGENTS = "agents"
    TOOLS = "tools"
    CREWAI = "crewai"

    # Input/Output
    INPUT_OUTPUT = "input_output"
    OUTPUT_PARSERS = "output_parsers"

    # Memory
    MEM0 = "mem0"
    ZEP = "zep"

    # Other
    OTHER = "other"


@dataclass
class ComponentInput:
    """Represents a component input field"""

    name: str
    display_name: str
    type: str
    required: bool = True
    options: Optional[list[str]] = None
    default: Optional[Any] = None
    info: Optional[str] = None

    @classmethod
    def from_template_field(cls, name: str, field_data: dict[str, Any]) -> "ComponentInput":
        """Create from Langflow API template field"""
        return cls(
            name=name,
            display_name=field_data.get("display_name", name),
            type=field_data.get("type", "str"),
            required=field_data.get("required", True),
            options=field_data.get("options"),
            default=field_data.get("value"),
            info=field_data.get("info"),
        )


@dataclass
class ComponentOutput:
    """Represents a component output"""

    name: str
    display_name: str
    method: str
    type: str = "Message"
    selected: str = "Message"

    @classmethod
    def from_api_output(cls, output_data: dict[str, Any]) -> "ComponentOutput":
        """Create from Langflow API output definition"""
        return cls(
            name=output_data.get("name", "output"),
            display_name=output_data.get("display_name", "Output"),
            method=output_data.get("method", "build"),
            type=output_data.get("type", "Message"),
            selected=output_data.get("selected", "Message"),
        )


@dataclass
class ComponentMetadata:
    """Full component metadata from Langflow API"""

    name: str
    display_name: str
    description: str
    category: str
    inputs: list[ComponentInput] = field(default_factory=list)
    outputs: list[ComponentOutput] = field(default_factory=list)
    base_classes: list[str] = field(default_factory=list)
    documentation: Optional[str] = None
    is_input: bool = False
    is_output: bool = False
    raw_template: Optional[dict[str, Any]] = None  # Complete component data from API

    @classmethod
    def from_api_component(
        cls, component_data: dict[str, Any], category: str
    ) -> "ComponentMetadata":
        """Create from Langflow API component data"""

        # Parse inputs from template
        inputs = []
        template = component_data.get("template", {})
        for field_name, field_data in template.items():
            if isinstance(field_data, dict) and not field_name.startswith("_"):
                # Skip internal fields
                if field_name in ["code", "_type"]:
                    continue
                inputs.append(ComponentInput.from_template_field(field_name, field_data))

        # Parse outputs
        outputs = []
        output_list = component_data.get("outputs", [])
        if output_list:
            for output_data in output_list:
                outputs.append(ComponentOutput.from_api_output(output_data))
        else:
            # Default output if none specified
            outputs.append(
                ComponentOutput(
                    name="output",
                    display_name="Output",
                    method="build",
                    type="Message",
                )
            )

        return cls(
            name=component_data.get("name", "Unknown"),
            display_name=component_data.get("display_name", "Unknown Component"),
            description=component_data.get("description", ""),
            category=category,
            inputs=inputs,
            outputs=outputs,
            base_classes=component_data.get("base_classes", []),
            documentation=component_data.get("documentation"),
            is_input=component_data.get("is_input", False),
            is_output=component_data.get("is_output", False),
            raw_template=component_data,  # Store complete component data
        )

    def get_input_by_name(self, name: str) -> Optional[ComponentInput]:
        """Get input field by name"""
        for input_field in self.inputs:
            if input_field.name == name:
                return input_field
        return None

    def get_output_by_name(self, name: str) -> Optional[ComponentOutput]:
        """Get output by name"""
        for output in self.outputs:
            if output.name == name:
                return output
        return None

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization"""
        return {
            "name": self.name,
            "display_name": self.display_name,
            "description": self.description,
            "category": self.category,
            "inputs": [
                {
                    "name": inp.name,
                    "display_name": inp.display_name,
                    "type": inp.type,
                    "required": inp.required,
                    "options": inp.options,
                    "default": inp.default,
                    "info": inp.info,
                }
                for inp in self.inputs
            ],
            "outputs": [
                {
                    "name": out.name,
                    "display_name": out.display_name,
                    "method": out.method,
                    "type": out.type,
                    "selected": out.selected,
                }
                for out in self.outputs
            ],
            "base_classes": self.base_classes,
            "documentation": self.documentation,
            "is_input": self.is_input,
            "is_output": self.is_output,
            "raw_template": self.raw_template,  # Include raw template
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ComponentMetadata":
        """Create from dictionary"""
        inputs = [
            ComponentInput(
                name=inp["name"],
                display_name=inp["display_name"],
                type=inp["type"],
                required=inp.get("required", True),
                options=inp.get("options"),
                default=inp.get("default"),
                info=inp.get("info"),
            )
            for inp in data.get("inputs", [])
        ]

        outputs = [
            ComponentOutput(
                name=out["name"],
                display_name=out["display_name"],
                method=out["method"],
                type=out.get("type", "Message"),
                selected=out.get("selected", "Message"),
            )
            for out in data.get("outputs", [])
        ]

        return cls(
            name=data["name"],
            display_name=data["display_name"],
            description=data["description"],
            category=data["category"],
            inputs=inputs,
            outputs=outputs,
            base_classes=data.get("base_classes", []),
            documentation=data.get("documentation"),
            is_input=data.get("is_input", False),
            is_output=data.get("is_output", False),
            raw_template=data.get("raw_template"),  # Load raw template
        )
