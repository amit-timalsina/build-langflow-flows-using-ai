"""
Langflow Node Library

Provides dynamic component discovery and cataloging from a running Langflow instance.
Supports 90+ component categories including AI models, vector stores, embeddings,
data processing, search, agents, tools, and more.
"""

from app.langflow.node_library.catalog import (
    generate_agent_catalog,
    generate_compact_catalog,
    generate_component_catalog,
    generate_essential_catalog,
    generate_rag_catalog,
)
from app.langflow.node_library.fetcher import (
    fetch_component_by_name,
    fetch_components_from_langflow,
)
from app.langflow.node_library.registry import ComponentRegistry

__all__ = [
    "fetch_components_from_langflow",
    "fetch_component_by_name",
    "ComponentRegistry",
    "generate_component_catalog",
    "generate_compact_catalog",
    "generate_essential_catalog",
    "generate_rag_catalog",
    "generate_agent_catalog",
]
