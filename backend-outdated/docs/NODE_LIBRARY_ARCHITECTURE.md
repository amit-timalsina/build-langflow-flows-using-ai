# Node Library Architecture

**Date:** October 23, 2025  
**Status:** Design Phase  
**Based On:** LANGFLOW_COMPONENTS_RESEARCH.md

---

## Overview

This document defines the architecture for a Node Library system that provides the Planner Agent with comprehensive knowledge of all available Langflow components without requiring LLM generation or hardcoded templates.

## Key Insights from Research

1. **Langflow has 90+ component categories** covering AI models, vector stores, data processing, search, agents, tools, etc.
2. **Components are discoverable via API** at `http://localhost:7860/api/v1/components`
3. **No LLM generation needed** - all component schemas are available at runtime
4. **Components have structured metadata** - inputs, outputs, types, descriptions
5. **Production-ready and tested** - used by thousands of Langflow users

## Architecture Goals

1. ✅ **Dynamic Discovery** - Fetch components from running Langflow instance
2. ✅ **Caching** - Store component metadata locally to avoid repeated API calls
3. ✅ **Queryable** - Search/filter components by name, category, capability
4. ✅ **Planner Integration** - Provide component catalog to Planner Agent
5. ✅ **Extensible** - Easy to add custom component mappings

## System Components

### 1. Component Fetcher (`node_library/fetcher.py`)

**Purpose:** Query Langflow API and retrieve all available components

**Key Functions:**
```python
async def fetch_components_from_langflow(
    base_url: str = "http://localhost:7860"
) -> dict[str, Any]:
    """
    Fetch all components from Langflow API.
    
    Returns:
        {
            "openai": [...],
            "pinecone": [...],
            "agents": [...],
            ...
        }
    """

async def fetch_component_by_name(
    component_name: str,
    base_url: str = "http://localhost:7860"
) -> dict[str, Any] | None:
    """Fetch single component details"""
```

**API Endpoint:**
```
GET http://localhost:7860/api/v1/components
```

**Response Structure:**
```json
{
  "openai": [
    {
      "display_name": "OpenAI",
      "description": "OpenAI model for text generation",
      "template": {
        "input_value": {
          "name": "input_value",
          "display_name": "Input",
          "type": "Message"
        },
        "model_name": {
          "name": "model_name",
          "display_name": "Model Name",
          "type": "str",
          "options": ["gpt-4o", "gpt-4", "gpt-3.5-turbo"]
        }
      },
      "outputs": [
        {
          "name": "text_output",
          "display_name": "Text",
          "method": "text_response"
        }
      ],
      "base_classes": ["LanguageModel"]
    }
  ]
}
```

### 2. Component Registry (`node_library/registry.py`)

**Purpose:** Cache, index, and query component metadata

**Class Structure:**
```python
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum

@dataclass
class ComponentInput:
    """Represents a component input field"""
    name: str
    display_name: str
    type: str
    required: bool = True
    options: Optional[List[str]] = None
    default: Optional[Any] = None

@dataclass
class ComponentOutput:
    """Represents a component output"""
    name: str
    display_name: str
    method: str
    type: str = "Message"

@dataclass
class ComponentMetadata:
    """Full component metadata"""
    name: str
    display_name: str
    description: str
    category: str
    inputs: List[ComponentInput]
    outputs: List[ComponentOutput]
    base_classes: List[str]
    
class ComponentCategory(Enum):
    """Component categories from research"""
    AI_MODELS = "ai_models"
    VECTOR_STORES = "vector_stores"
    DATA_PROCESSING = "data_processing"
    EMBEDDINGS = "embeddings"
    SEARCH = "search"
    AGENTS = "agents"
    TOOLS = "tools"
    INPUT_OUTPUT = "input_output"
    MEMORY = "memory"
    # ... 90+ categories

class ComponentRegistry:
    """Registry for all Langflow components"""
    
    def __init__(self):
        self.components: Dict[str, ComponentMetadata] = {}
        self.by_category: Dict[str, List[str]] = {}
        self.by_capability: Dict[str, List[str]] = {}
        
    async def initialize(self, langflow_url: str = "http://localhost:7860"):
        """Fetch and cache all components"""
        
    def get_component(self, name: str) -> Optional[ComponentMetadata]:
        """Get component by name"""
        
    def get_by_category(self, category: str) -> List[ComponentMetadata]:
        """Get all components in category"""
        
    def search(self, query: str) -> List[ComponentMetadata]:
        """Search components by name/description"""
        
    def get_all_categories(self) -> List[str]:
        """Get list of all categories"""
        
    def get_compatible_components(
        self, 
        input_type: str,
        output_type: str
    ) -> List[ComponentMetadata]:
        """Find components that can connect"""
```

### 3. Component Catalog Generator (`node_library/catalog.py`)

**Purpose:** Generate formatted catalog for Planner Agent

**Key Functions:**
```python
def generate_component_catalog(
    registry: ComponentRegistry,
    categories: Optional[List[str]] = None
) -> str:
    """
    Generate markdown catalog of components for Planner.
    
    Args:
        registry: Component registry
        categories: Filter to specific categories (None = all)
        
    Returns:
        Formatted markdown catalog
    """

def generate_category_summary(category: str, components: List[ComponentMetadata]) -> str:
    """Generate summary for one category"""

def generate_component_description(component: ComponentMetadata) -> str:
    """Generate description for one component"""
```

**Output Format (for Planner):**
```markdown
## Available Langflow Components

### AI Models (25 components)
- **OpenAI**: GPT-4o, GPT-4, GPT-3.5-turbo models
  - Inputs: input_value (Message), model_name (str), temperature (float)
  - Outputs: text_output (Message)
  
- **Anthropic**: Claude models
  - Inputs: input_value (Message), model (str)
  - Outputs: text_output (Message)

### Vector Stores (17 components)
- **Pinecone**: Pinecone vector database
  - Inputs: texts (List[str]), embeddings (Embeddings), index_name (str)
  - Outputs: vector_store (VectorStore)
  
- **ChromaDB**: Local vector database
  - Inputs: texts (List[str]), embeddings (Embeddings)
  - Outputs: vector_store (VectorStore)

### Embeddings (10 components)
- **OpenAI Embeddings**: text-embedding-3-large, text-embedding-3-small
  - Inputs: model (str)
  - Outputs: embeddings (Embeddings)

... (90+ categories)
```

### 4. Integration with Planner (`agents/planner.py`)

**Updated Planner Instructions:**
```python
async def create_planner_agent(
    registry: ComponentRegistry,
    agent_hooks: Optional[AgentHooks] = None
) -> Agent:
    """Create planner with full component catalog"""
    
    # Generate component catalog
    catalog = generate_component_catalog(registry)
    
    instructions = f"""You are a Langflow flow architect...

## Available Components

{catalog}

## Your Task
Design flows using the components listed above. You have access to 90+ 
component categories covering:
- AI Models (OpenAI, Anthropic, Google, Mistral, etc.)
- Vector Stores (Pinecone, Chroma, Qdrant, etc.)
- Data Processing (Text splitters, loaders, parsers)
- Embeddings (OpenAI, Cohere, HuggingFace)
- Search (Tavily, SerpAPI, DuckDuckGo)
- Agents & Tools
- And much more...

When designing flows:
1. Use component names exactly as listed above
2. Connect components with compatible input/output types
3. Leverage specialized components for specific tasks (RAG, search, etc.)
"""
    
    return Agent(
        name="FlowPlanner",
        model="gpt-4o",
        instructions=instructions,
        ...
    )
```

## Implementation Plan

### Phase 1: Core Infrastructure ✅
- [x] Research Langflow components (DONE)
- [ ] Create `node_library/` package structure
- [ ] Implement `fetcher.py` for API calls
- [ ] Implement `registry.py` for caching
- [ ] Add unit tests

### Phase 2: Catalog Generation
- [ ] Implement `catalog.py` for markdown generation
- [ ] Create category groupings
- [ ] Add search/filter capabilities
- [ ] Generate example component descriptions

### Phase 3: Planner Integration
- [ ] Update `planner.py` to use ComponentRegistry
- [ ] Pass component catalog in instructions
- [ ] Update FlowSpec validation to use registry
- [ ] Test with complex flows (RAG, multi-agent)

### Phase 4: Advanced Features
- [ ] Cache components to local JSON file
- [ ] Add component compatibility checking
- [ ] Support custom component registration
- [ ] Add component usage analytics

## File Structure

```
backend/
├── app/
│   └── langflow/
│       ├── node_library/           # NEW
│       │   ├── __init__.py
│       │   ├── fetcher.py          # API calls to Langflow
│       │   ├── registry.py         # Component caching/indexing
│       │   ├── catalog.py          # Markdown catalog generator
│       │   └── schemas.py          # Component metadata models
│       ├── agents/
│       │   └── planner.py          # UPDATED - uses registry
│       └── schemas.py              # FlowSpec, NodeSpec, etc.
├── node_library_cache/             # NEW - cached components
│   └── components.json
└── NODE_LIBRARY_ARCHITECTURE.md   # This file
```

## API Usage Examples

### Fetch All Components
```python
from app.langflow.node_library import ComponentRegistry

# Initialize registry
registry = ComponentRegistry()
await registry.initialize(langflow_url="http://localhost:7860")

# Get all categories
categories = registry.get_all_categories()
print(f"Found {len(categories)} categories")

# Get OpenAI components
openai_components = registry.get_by_category("openai")
for comp in openai_components:
    print(f"- {comp.display_name}: {comp.description}")
```

### Search Components
```python
# Search for RAG-related components
rag_components = registry.search("retriever")
print(f"Found {len(rag_components)} retriever components")

# Find components by capability
vector_stores = registry.get_by_category("vector_stores")
embeddings = registry.get_by_category("embeddings")
text_splitters = registry.get_by_category("textsplitters")
```

### Generate Catalog for Planner
```python
from app.langflow.node_library import generate_component_catalog

# Generate full catalog
full_catalog = generate_component_catalog(registry)

# Generate filtered catalog (RAG components only)
rag_catalog = generate_component_catalog(
    registry,
    categories=["vector_stores", "embeddings", "textsplitters", "documentloaders"]
)
```

## Benefits

### 1. **No LLM Generation** ✅
- Components come from Langflow API, not LLM hallucination
- Guaranteed compatibility with Langflow
- Always up-to-date with latest components

### 2. **Comprehensive Coverage** ✅
- 90+ component categories vs. 5 hardcoded
- Supports RAG, multi-agent, search, data processing
- Can generate complex production workflows

### 3. **Performance** ✅
- Cache components locally (load once, use many times)
- Fast component lookup by name/category
- No repeated API calls during planning

### 4. **Reliability** ✅
- Type-safe component metadata
- Validated inputs/outputs
- Production-tested components

### 5. **Maintainability** ✅
- Auto-discover new components when Langflow updates
- No manual template maintenance
- Easy to extend with custom components

## Example: RAG Flow with Node Library

**Before (Limited to 5 hardcoded types):**
```python
# Could only generate: Note, Calculator, Prompt, Agent, ChatOutput
# Cannot build RAG workflows
```

**After (With Node Library):**
```python
# Planner can now design:
# 1. TextInput → SplitText → OpenAI Embeddings → Pinecone
# 2. User Query → Pinecone Retriever → Prompt Template → OpenAI GPT-4o → ChatOutput

# Generated FlowSpec:
{
    "nodes": [
        {"node_type": "TextInput", "display_name": "Document Input"},
        {"node_type": "RecursiveCharacterTextSplitter", "display_name": "Split Text"},
        {"node_type": "OpenAIEmbeddings", "config": {"model": "text-embedding-3-large"}},
        {"node_type": "Pinecone", "config": {"index_name": "my-index"}},
        {"node_type": "PineconeRetriever"},
        {"node_type": "PromptTemplate"},
        {"node_type": "OpenAI", "config": {"model": "gpt-4o"}},
        {"node_type": "ChatOutput"}
    ],
    "edges": [...],
}
```

## Testing Strategy

### Unit Tests
```python
# test_node_library/test_fetcher.py
async def test_fetch_components():
    components = await fetch_components_from_langflow()
    assert "openai" in components
    assert "pinecone" in components

# test_node_library/test_registry.py
def test_component_registry():
    registry = ComponentRegistry()
    await registry.initialize()
    
    # Test get by name
    openai = registry.get_component("OpenAI")
    assert openai.display_name == "OpenAI"
    
    # Test search
    results = registry.search("vector")
    assert len(results) > 0

# test_node_library/test_catalog.py
def test_catalog_generation():
    catalog = generate_component_catalog(registry)
    assert "## Available Langflow Components" in catalog
    assert "OpenAI" in catalog
    assert "Pinecone" in catalog
```

### Integration Tests
```python
# test_integration/test_rag_flow.py
async def test_generate_rag_flow():
    """Test generating RAG workflow with node library"""
    registry = ComponentRegistry()
    await registry.initialize()
    
    planner = create_planner_agent(registry)
    spec = await plan_flow_with_agent(
        planner,
        "Create a RAG system that indexes documents and answers questions"
    )
    
    # Should use RAG components
    node_types = [n.node_type for n in spec.nodes]
    assert "OpenAIEmbeddings" in node_types
    assert any("Retriever" in t for t in node_types)
    assert any("Pinecone" in t or "Chroma" in t for t in node_types)
```

## Performance Considerations

### Caching Strategy
```python
# Load components once at startup
@lru_cache(maxsize=1)
def get_global_registry() -> ComponentRegistry:
    """Singleton registry loaded once"""
    registry = ComponentRegistry()
    asyncio.run(registry.initialize())
    return registry

# Or cache to disk
def save_components_cache(registry: ComponentRegistry, path: str):
    """Save to JSON for faster loading"""
    with open(path, "w") as f:
        json.dump(registry.to_dict(), f)

def load_components_cache(path: str) -> ComponentRegistry:
    """Load from cached JSON"""
    with open(path) as f:
        data = json.load(f)
    return ComponentRegistry.from_dict(data)
```

### Catalog Size Management
```python
# Option 1: Full catalog (all 90+ categories)
full_catalog = generate_component_catalog(registry)  # ~50KB

# Option 2: Filtered catalog (top categories only)
essential_catalog = generate_component_catalog(
    registry,
    categories=["openai", "agents", "input_output", "tools"]
)  # ~5KB

# Option 3: On-demand component details
# Send category list in instructions, fetch details when needed
```

## Migration Path

### Current System → Node Library

**Step 1:** Keep existing hardcoded templates
```python
# Backwards compatible - existing flows work
```

**Step 2:** Add node library alongside
```python
# New flows use node library
# Old flows use hardcoded templates
```

**Step 3:** Gradually migrate
```python
# Update planner to prefer node library
# Fall back to hardcoded templates if API unavailable
```

**Step 4:** Full migration
```python
# Remove hardcoded templates
# 100% node library
```

## Success Metrics

- ✅ Support 90+ component categories (vs. 5 today)
- ✅ Generate RAG workflows
- ✅ Generate multi-agent workflows
- ✅ Generate data processing pipelines
- ✅ <100ms component lookup time
- ✅ <2s catalog generation time
- ✅ 100% compatibility with Langflow API

## Next Steps

1. ✅ Review architecture (this document)
2. ⏳ Implement `fetcher.py` and `registry.py`
3. ⏳ Test component fetching from Langflow
4. ⏳ Implement catalog generator
5. ⏳ Integrate with Planner Agent
6. ⏳ Test RAG flow generation end-to-end

---

**Status:** Ready for implementation  
**Estimated Effort:** 4-6 hours  
**Priority:** High (unlocks 90+ components vs. 5)
