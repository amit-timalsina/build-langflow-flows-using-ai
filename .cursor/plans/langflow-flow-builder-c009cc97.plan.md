<!-- c009cc97-bdce-45f2-ac03-1f7357488b62 51bdc42f-6e97-4c57-be3a-0b406fbddea2 -->
# Dynamic Component Support for All Langflow Components

## Problem Statement

Current implementation only supports 7 hardcoded node types (ChatInput, ChatOutput, Note, Prompt, OpenAIModel, Agent, Calculator) via specific `NodeSpec` classes in `backend/app/langflow/schemas.py`. The architecture was designed to support all 291+ components, but:

1. `FlowSpec.nodes` union type only includes 7 specific NodeSpec types
2. `generate_agent_catalog()` is used instead of full catalog
3. Flow Generator Agent receives limited component schemas
4. `build_flow_from_spec()` has hardcoded `isinstance()` checks for each node type

## Solution Architecture

### Phase 1: Dynamic Schema Generation

**File: `backend/app/langflow/schemas.py`**

Replace hardcoded NodeSpec classes with a dynamic `GenericNodeSpec`:

```python
class GenericNodeSpec(BaseModel):
    """Generic specification for any Langflow component."""
    
    model_config = ConfigDict(extra="forbid")
    
    component_name: str = Field(
        description="Exact component name from registry (e.g., 'OpenAIModel', 'Pinecone', 'WebSearchTool')"
    )
    field_values: dict[str, Any] = Field(
        default_factory=dict,
        description="Field values to set on the component. Keys are field names, values are the field values."
    )
```

Keep `ChatInputNodeSpec`, `ChatOutputNodeSpec`, and `NoteNodeSpec` for special handling (UI elements), but make all other nodes use `GenericNodeSpec`.

Update `FlowSpec.nodes`:

```python
nodes: list[
    ChatInputNodeSpec
    | NoteNodeSpec
    | GenericNodeSpec
    | ChatOutputNodeSpec
] = Field(...)
```

Update `EdgeSpec.connection_type` to be more generic:

```python
connection_type: str = Field(
    description="Type of connection between nodes. Common types: 'data', 'message', 'tool', 'vector_store', etc."
)
```

### Phase 2: Full Component Catalog

**File: `backend/app/langflow/node_library/catalog.py`**

Create new function `generate_full_catalog_for_planner()`:

```python
def generate_full_catalog_for_planner(registry: ComponentRegistry) -> str:
    """
    Generate complete catalog with name + description only for Planner.
    
    Format:
    ### CATEGORY_NAME (N components)
    - **ComponentName**: One-line description
    - **ComponentName2**: One-line description
    ...
    
    This is compact enough for the Planner (~7000-8000 tokens).
    """
```

Create new function `generate_detailed_schemas_for_components()`:

```python
def generate_detailed_schemas_for_components(
    registry: ComponentRegistry,
    component_names: list[str]
) -> dict[str, dict[str, Any]]:
    """
    Generate detailed input/output schemas for specific components.
    
    Used by Flow Generator Agent after Planner selects components.
    Returns dict mapping component_name -> {description, inputs, outputs}
    """
```

### Phase 3: Update Context Creators

**File: `backend/app/agents/planning_context.py`**

Update `create_planning_context()` to use full catalog:

```python
def create_planning_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    full_component_catalog: str,  # Changed from component_catalog
) -> str:
    # ... existing code ...
    
    # Add full component catalog (name + description only)
    context_parts.append("\n## Available Components")
    context_parts.append(full_component_catalog)
    
    # Update instructions to emphasize component selection
    context_parts.append("""
Your task:
1. Understand user requirements
2. Select appropriate components from the FULL catalog (all 291+ components available)
3. Create a Plan with:
   - plan_detail: Detailed flow description
   - component_names: List of EXACT component names from catalog
   
Guidelines:
- You have access to ALL Langflow components
- Always include ChatInput and ChatOutput
- Choose components that best match requirements
- Use exact component names from the catalog
""")
```

**File: `backend/app/agents/flow_context.py`**

Update `create_flow_context()` to receive detailed schemas for selected components only:

```python
def create_flow_context(
    conversation_history: List[Dict[str, Any]],
    current_state: FlowSessionState,
    plan: Plan,
    component_schemas: Dict[str, Any],  # Detailed schemas for Plan.component_names only
) -> str:
    # ... existing code ...
    
    # Add detailed component schemas (inputs/outputs for selected components)
    context_parts.append("\n## Component Schemas")
    for component_name in plan.component_names:
        if component_name in component_schemas:
            schema = component_schemas[component_name]
            context_parts.append(f"### {component_name}")
            context_parts.append(f"**Description**: {schema['description']}")
            
            # Format inputs
            context_parts.append("**Inputs**:")
            for inp in schema['inputs']:
                required_str = "REQUIRED" if inp.get('required') else "optional"
                context_parts.append(f"  - `{inp['name']}` ({inp['type']}) - {required_str}")
            
            # Format outputs
            context_parts.append("**Outputs**:")
            for out in schema['outputs']:
                context_parts.append(f"  - `{out['name']}` ({out['type']})")
    
    # Update instructions for GenericNodeSpec
    context_parts.append("""
## Node Creation Instructions

For each component, create a GenericNodeSpec:
- component_name: Exact name from the component schemas above
- field_values: Dict of field_name -> value for required/desired inputs

Example:
{
  "component_name": "OpenAIModel",
  "field_values": {
    "model_name": "gpt-4o-mini",
    "system_message": "You are a helpful assistant",
    "temperature": 0.7
  }
}

Special nodes (use specific specs):
- ChatInput: Use ChatInputNodeSpec
- ChatOutput: Use ChatOutputNodeSpec  
- Note: Use NoteNodeSpec for documentation
""")
```

### Phase 4: Update Flow Builder

**File: `backend/app/langflow/flow_generator.py`**

Replace hardcoded `isinstance()` checks with dynamic node building:

```python
def build_flow_from_spec(spec: FlowSpec, registry: ComponentRegistry) -> dict[str, Any]:
    builder = FlowBuilder(name=spec.name, description=spec.description)
    node_ids: list[str] = []
    node_types: list[str] = []

    for index, node_spec in enumerate(spec.nodes):
        position = calculate_grid_position(index, columns=5, spacing_x=450, spacing_y=400, offset_x=700, offset_y=70)

        # Handle special UI nodes
        if isinstance(node_spec, ChatInputNodeSpec):
            node = build_node_from_registry(registry, "ChatInput", position=position, field_values={"input_value": node_spec.input_value or ""})
            node_ids.append(node["id"])
            node_types.append("ChatInput")
            builder.add_node(node)
            
        elif isinstance(node_spec, NoteNodeSpec):
            node = build_note_node(text=node_spec.content, position=position)
            node_ids.append(node["id"])
            node_types.append("note")
            builder.add_node(node)
            
        elif isinstance(node_spec, ChatOutputNodeSpec):
            node = build_node_from_registry(registry, "ChatOutput", position=position)
            node_ids.append(node["id"])
            node_types.append("ChatOutput")
            builder.add_node(node)
            
        elif isinstance(node_spec, GenericNodeSpec):
            # Dynamic handling for ANY component
            component_name = node_spec.component_name
            
            # Verify component exists in registry
            if component_name not in registry.components:
                raise ValueError(f"Component '{component_name}' not found in registry")
            
            # Build node with provided field values
            node = build_node_from_registry(
                registry,
                component_name,
                position=position,
                field_values=node_spec.field_values
            )
            node_ids.append(node["id"])
            node_types.append(component_name)
            builder.add_node(node)
        
        else:
            raise ValueError(f"Unknown node spec type: {type(node_spec)}")

    # Edge creation remains similar but uses dynamic connection types
    for edge_spec in spec.edges:
        source_id = node_ids[edge_spec.source_node_index]
        target_id = node_ids[edge_spec.target_node_index]
        
        # Use generic edge builder that infers connection based on component types
        builder.add_edge_auto(source_id, target_id, edge_spec.connection_type)
    
    return builder.build()
```

**File: `backend/app/langflow/flow_builder.py`**

Add new method `add_edge_auto()` that intelligently connects nodes:

```python
def add_edge_auto(self, source_id: str, target_id: str, connection_hint: str) -> None:
    """
    Automatically create edge between nodes based on their types.
    
    Inspects source node outputs and target node inputs to find compatible connection.
    Uses connection_hint as guidance.
    """
    source_node = self._find_node(source_id)
    target_node = self._find_node(target_id)
    
    # Get component metadata from registry
    source_comp = self.registry.get_component(source_node['data']['type'])
    target_comp = self.registry.get_component(target_node['data']['type'])
    
    # Find compatible output -> input connection
    # Match by type compatibility or connection_hint
    # Create edge with proper source_handle and target_handle
```

### Phase 5: Update Orchestrator

**File: `backend/app/orchestrator.py`**

Update `initialize()` to generate full catalog:

```python
async def initialize(self) -> None:
    if self.component_registry is None:
        self.component_registry = ComponentRegistry()
        await self.component_registry.initialize(
            langflow_url="http://localhost:7860",
            use_cache=True,
            force_refresh=False,
        )

        # Generate FULL catalog for Planner (name + description only)
        from .langflow.node_library.catalog import generate_full_catalog_for_planner
        self.component_catalog = generate_full_catalog_for_planner(self.component_registry)

        # Build ALL component schemas (for Flow Generator to use after planning)
        self.component_schemas = {
            name: {
                "description": comp.description,
                "inputs": [
                    {
                        "name": inp.name,
                        "display_name": inp.display_name,
                        "type": inp.type,
                        "required": inp.required,
                    }
                    for inp in comp.inputs
                ],
                "outputs": [
                    {
                        "name": out.name,
                        "display_name": out.display_name,
                        "type": out.type,
                    }
                    for out in comp.outputs
                ],
            }
            for name, comp in self.component_registry.components.items()
        }
```

Update `_generate_flow()` to pass only selected component schemas:

```python
async def _generate_flow(self, thread_id: str, plan: Plan) -> FlowSpec:
    state = get_flow_state(thread_id)
    
    # Get detailed schemas for ONLY the components in the plan
    selected_schemas = {
        name: self.component_schemas[name]
        for name in plan.component_names
        if name in self.component_schemas
    }
    
    # Create flow context with selected schemas
    flow_context = create_flow_context(
        state.conversation_history,
        state,
        plan,
        selected_schemas  # Only ~10-30 components, not all 291
    )
    
    # ... rest of flow generation
```

### Phase 6: Update Agent Instructions

**File: `backend/app/agents/planner_agent.py`**

Update system prompt to emphasize full component access:

```python
PLANNER_SYSTEM_PROMPT = """
You are a Langflow flow planning expert with access to ALL 291+ Langflow components.

Your task:
1. Analyze user requirements carefully
2. Browse the COMPLETE component catalog (all categories)
3. Select the BEST components for the task
4. Create a detailed Plan

You have access to:
- All LLM providers (OpenAI, Anthropic, Google, Cohere, etc.)
- All vector stores (Pinecone, Chroma, Qdrant, Weaviate, etc.)
- All document loaders (PDF, Web, Notion, Google Drive, etc.)
- All tools (Web search, Calculator, Wikipedia, etc.)
- All embeddings (OpenAI, Cohere, HuggingFace, etc.)
- All agents and toolkits

Guidelines:
- ALWAYS include ChatInput (first) and ChatOutput (last)
- Use EXACT component names from the catalog
- Select components that best match requirements
- Consider the full catalog, not just common components
"""
```

**File: `backend/app/agents/flow_agent.py`**

Update system prompt for GenericNodeSpec usage:

```python
FLOW_GENERATOR_SYSTEM_PROMPT = """
You are a Langflow flow generator that creates FlowSpec from Plans.

Node Types:
1. ChatInputNodeSpec - for user input (always first)
2. ChatOutputNodeSpec - for output (always last)
3. NoteNodeSpec - for documentation
4. GenericNodeSpec - for ALL other components

GenericNodeSpec format:
{
  "component_name": "ExactComponentName",
  "field_values": {
    "field_name": "value",
    ...
  }
}

You will receive detailed schemas (inputs/outputs) for each component in the Plan.
Use these schemas to:
1. Set required field values
2. Configure optional fields as needed
3. Understand component capabilities

Edge Creation:
- Use descriptive connection_type strings
- Common types: "message", "data", "tool", "vector_store", "embedding"
- Ensure data flows from input to output
"""
```

### Phase 7: Update Validator

**File: `backend/app/validator.py`**

Update `FlowValidator` to handle GenericNodeSpec:

```python
def _validate_node_spec(self, node_spec: Any, index: int) -> None:
    """Validate a single node specification."""
    
    if isinstance(node_spec, GenericNodeSpec):
        # Validate component exists in registry
        if node_spec.component_name not in self.component_registry.components:
            self.errors.append(
                ValidationError(
                    error_type="semantic",
                    severity="error",
                    message=f"Unknown component: {node_spec.component_name}",
                    node_index=index,
                    suggested_fix=f"Use a valid component name from the registry"
                )
            )
            return
        
        # Validate field_values against component schema
        component = self.component_registry.get_component(node_spec.component_name)
        self._validate_field_values(node_spec.field_values, component, index)
    
    # ... existing validation for other node types
```

## Implementation Steps

1. **Update schemas** (`backend/app/langflow/schemas.py`)

                                                - Add `GenericNodeSpec` class
                                                - Update `FlowSpec.nodes` union type
                                                - Make `EdgeSpec.connection_type` a string field

2. **Update catalog generation** (`backend/app/langflow/node_library/catalog.py`)

                                                - Add `generate_full_catalog_for_planner()` 
                                                - Add `generate_detailed_schemas_for_components()`

3. **Update context creators** (`backend/app/agents/planning_context.py`, `flow_context.py`)

                                                - Use full catalog in planning context
                                                - Use selected schemas in flow context

4. **Update flow builder** (`backend/app/langflow/flow_generator.py`, `flow_builder.py`)

                                                - Replace hardcoded checks with GenericNodeSpec handling
                                                - Add `add_edge_auto()` for intelligent edge creation

5. **Update orchestrator** (`backend/app/orchestrator.py`)

                                                - Generate full catalog on initialization
                                                - Pass selected schemas to flow generator

6. **Update agent prompts** (`backend/app/agents/planner_agent.py`, `flow_agent.py`)

                                                - Emphasize full component access
                                                - Document GenericNodeSpec usage

7. **Update validator** (`backend/app/validator.py`)

                                                - Add GenericNodeSpec validation
                                                - Validate field_values against component schemas

8. **Test with diverse components**

                                                - Create flows with vector stores (Pinecone, Chroma)
                                                - Create flows with document loaders (PDF, Web)
                                                - Create flows with different LLM providers (Anthropic, Google)
                                                - Verify all 291+ components are accessible

## Token Budget Analysis

**Planner Context** (~8500 tokens):

- Conversation history: ~500 tokens
- Full catalog (name + description): ~7000 tokens
- System prompt: ~1000 tokens

**Flow Generator Context** (~5000 tokens):

- Conversation history: ~500 tokens
- Plan: ~200 tokens
- Selected component schemas (30 components × 120 tokens): ~3600 tokens
- System prompt: ~700 tokens

This matches the architecture.excalidraw token estimates and stays well within model limits.

## Benefits

1. **Future-proof**: Automatically supports new Langflow components
2. **Flexible**: Users can access all 291+ components
3. **Scalable**: Token usage scales with selected components, not total catalog
4. **Maintainable**: No hardcoded node types to update
5. **Powerful**: Enables complex flows (RAG, multi-agent, web scraping, etc.)

### To-dos

- [ ] Reorganize project: rename backend/frontend to outdated, create fresh directories
- [ ] Set up new backend with FastAPI, dependencies, and project structure
- [ ] Implement core schemas: Plan, FlowSpec, ValidationResult, FlowSessionState
- [ ] Implement deterministic flow validator with comprehensive checks
- [ ] Implement context creators: planning_context, flow_context, retry_context
- [ ] Implement Planner Agent with instructions and Plan output schema
- [ ] Implement Flow Generator Agent with instructions and FlowSpec output
- [ ] Implement Retry Agent for fixing validation errors
- [ ] Implement Langflow API client: create, update, run, get flow
- [ ] Implement orchestrator with full pipeline and retry loop
- [ ] Implement thread state management for tracking active flows
- [ ] Implement ChatKit tools: create_or_update_flow, test_flow, start_new_flow
- [ ] Implement custom widget schemas: FlowStatusWidget, FlowTestResultWidget, ValidationErrorWidget
- [ ] Implement FlowBuilderServer with agent and tool integration
- [ ] Set up new frontend with React, TypeScript, Vite, and ChatKit dependencies
- [ ] Implement ChatKitPanel component with widget rendering
- [ ] Implement custom widget renderers for flow status, test results, errors
- [ ] Implement Home layout with chat panel and info sidebar
- [ ] Write comprehensive agent instructions for planner, flow generator, retry, and main assistant
- [ ] Test full pipeline end-to-end with various flow creation scenarios
- [ ] Write README, USAGE guide, and code documentation