# AI-Powered Langflow Flow Generator - Architecture

## Overview

This system enables automated generation of Langflow workflows using Large Language Models (LLMs). Instead of manually designing flows in the Langflow UI, users can describe their desired workflow in natural language, and the system will automatically generate a complete, working flow with proper nodes, connections, and configurations.

**Key Achievement**: From a simple text prompt like "Create a SaaS Pricing Calculator", the system generates a complete flow with 5 nodes, 3 edges, custom prompts, and proper agent configuration - all without manual intervention.

---

## System Architecture

```
┌─────────────────┐
│  User Request   │
│  (Natural Lang) │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────┐
│           OpenAI Agents SDK (exp.py)                    │
│  ┌───────────────────────────────────────────────────┐ │
│  │  create_langflow_flow() Function Tool              │ │
│  │  - Orchestrates the entire flow creation process   │ │
│  └───────────────────────────────────────────────────┘ │
└───────────────────┬─────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
┌──────────────┐      ┌──────────────────┐
│ Flow Planner │      │  Flow Generator  │
│ (LLM-based)  │─────▶│   (Rule-based)   │
└──────────────┘      └──────────────────┘
        │                       │
        │ FlowSpec              │ Langflow JSON
        │ (Pydantic)            │
        ▼                       ▼
┌──────────────────────────────────────┐
│      Langflow API (localhost:7860)   │
│  - Creates flow in Langflow instance │
└──────────────────────────────────────┘
```

---

## Core Components

### 1. Flow Planner (`app/langflow/flow_planner.py`)

**Purpose**: Uses GPT-4o with structured outputs to generate complete flow specifications from natural language descriptions.

**Key Features**:
- **Structured Output**: Leverages OpenAI's `beta.chat.completions.parse` API to guarantee valid Pydantic schemas
- **Comprehensive System Prompt**: Teaches the LLM about Langflow architecture, node types, and connection patterns
- **Intelligent Design**: LLM understands when to use prompt nodes, agents, tools, and outputs

**Input**: Natural language description (e.g., "Create a SaaS pricing calculator")

**Output**: `FlowSpec` Pydantic model containing:
- Flow metadata (name, description, tags)
- Node specifications (type, configuration, prompts)
- Edge specifications (connections between nodes)
- Custom field definitions for dynamic inputs

**Example System Prompt Excerpt**:
```
You are a Langflow expert. Design a complete flow including:
- Prompt nodes for input gathering
- Agent nodes for LLM processing
- Tool nodes for calculations
- Output nodes for results
```

---

### 2. Flow Schemas (`app/langflow/schemas.py`)

**Purpose**: Pydantic v2 models defining the structure of LLM-generated flow specifications.

**Key Design Decisions**:

1. **Optional Fields for Defaults**: All fields with default values are marked as `Optional` to satisfy OpenAI's structured output requirements
   ```python
   field_values: Optional[dict[str, str]] = None
   temperature: Optional[float] = None
   ```

2. **No Tuples**: Changed from `tuple[int, int]` to separate fields to avoid OpenAI schema validation errors
   ```python
   # Before: size: tuple[int, int]
   # After:
   width: Optional[int] = None
   height: Optional[int] = None
   ```

3. **Connection Type Literals**: Uses Literal types for type-safe edge connections
   ```python
   connection_type: Literal["prompt_to_agent", "tool_to_agent", "agent_to_output"]
   ```

**Schema Hierarchy**:
```
FlowSpec (root)
├── PromptNodeSpec
│   ├── template_text: str
│   └── custom_fields: Optional[dict]
├── AgentNodeSpec
│   ├── system_prompt: str
│   └── temperature: Optional[float]
├── ToolNodeSpec
│   └── tool_type: Literal["calculator"]
├── NoteNodeSpec
│   ├── note_text: str
│   └── width/height: Optional[int]
├── ChatOutputNodeSpec
└── EdgeSpec
    ├── source_index: int
    ├── target_index: int
    └── connection_type: Literal[...]
```

---

### 3. Node Templates (`app/langflow/node_templates.py`)

**Purpose**: Factory functions that generate complete Langflow-compatible node JSON structures.

**Why Templates?**: Langflow nodes are complex JSON objects with ~50-100 fields including metadata, component code, input/output definitions, and UI configuration. Templates encapsulate this complexity.

**Available Node Types**:

1. **PromptNode**: Creates prompt templates with dynamic variables
   - Supports custom fields (e.g., `{infrastructure_cost}`)
   - Generates input UI elements automatically
   
2. **AgentNode**: OpenAI-powered agent with tool support
   - Configurable system prompts
   - Temperature and model settings
   - Tool input handling

3. **CalculatorNode**: Arithmetic computation tool
   - Converts to "Tool" type for agent consumption
   
4. **ChatOutputNode**: Displays results in Langflow playground
   - Handles Message, Data, and DataFrame types

5. **NoteNode**: Documentation and annotations
   - Customizable size and content

**Example Template Structure**:
```python
def create(node_id: str, template_text: str, custom_fields: dict) -> dict:
    return {
        "data": {
            "id": node_id,
            "type": "Prompt",
            "node": {
                "template": { ... },
                "custom_fields": custom_fields,
                "outputs": [ ... ]
            }
        },
        "position": { "x": 0, "y": 0 },
        "type": "genericNode"
    }
```

---

### 4. Flow Builder (`app/langflow/flow_builder.py`)

**Purpose**: Assembles complete flows from individual nodes and manages edge creation.

**Key Responsibilities**:

1. **Node Management**:
   - Adds nodes to the flow
   - Calculates grid-based positioning
   
2. **Edge Creation** (Critical Component):
   - Generates proper Langflow edge format with encoded handles
   - Creates complex edge IDs required for validation
   
3. **Flow Assembly**:
   - Combines nodes, edges, and metadata
   - Adds viewport configuration

**Edge Format Discovery**:

The edge ID format was critical to success. Langflow requires:
```python
# Edge ID must include full encoded handle data
edge_id = f"reactflow__edge-{source_id}{encoded_source_handle}-{target_id}{encoded_target_handle}"

# Where encoded_handle replaces ' with œ:
encoded = str(handle_dict).replace("'", "œ")
# Example: {œdataTypeœ: œPromptœ, œidœ: œPrompt-xyzœ, ...}
```

**Why This Matters**: Without the full handle data in the edge ID, Langflow cannot validate connections and removes them as invalid.

---

### 5. Flow Generator (`app/langflow/flow_generator.py`)

**Purpose**: Converts LLM-generated `FlowSpec` into actual Langflow JSON.

**Process**:

1. **Create FlowBuilder** with flow metadata
2. **Generate Nodes** from specifications:
   ```python
   for node_spec in flow_spec.nodes:
       if node_spec.node_type == "prompt":
           node = PromptNode.create(...)
       elif node_spec.node_type == "agent":
           node = AgentNode.create(...)
       # ... etc
   ```
3. **Create Edges** based on connection types:
   ```python
   if edge_spec.connection_type == "prompt_to_agent":
       builder.add_edge(
           source_id=prompt_id,
           source_handle="prompt",
           source_type="Prompt",
           target_id=agent_id,
           target_field="input_value",
           target_types=["Message"]
       )
   ```
4. **Build Final JSON** with all components

**None Handling Pattern**:
```python
# Handle Optional fields with fallbacks
field_values = node_spec.field_values or {}
temperature = node_spec.temperature or 0.1
```

---

### 6. Main Orchestrator (`exp.py`)

**Purpose**: OpenAI Agents SDK entry point with the flow creation function tool.

**Flow Creation Steps**:

1. **Plan Flow**: Call LLM to generate `FlowSpec`
   ```python
   flow_spec = await plan_flow(description, openai_client)
   ```

2. **Build Flow**: Convert spec to Langflow JSON
   ```python
   created_flow = build_flow_from_spec(flow_spec)
   ```

3. **Save Flow**: Store JSON to `generated_flows/` for inspection
   ```python
   timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
   Path(f"generated_flows/{name}_{timestamp}.json").write_text(json.dumps(created_flow))
   ```

4. **Post to Langflow**: Upload via REST API
   ```python
   response = httpx.post(
       f"{langflow_url}/api/v1/flows/",
       json=created_flow,
       headers={"x-api-key": api_key}
   )
   ```

5. **Return Result**: Provide flow ID and success confirmation

---

## Data Flow

```
User Prompt: "Create a SaaS Pricing Calculator"
        ↓
┌──────────────────────────────────────────────────┐
│ Step 1: LLM Planning (plan_flow)                 │
│ - GPT-4o analyzes requirements                   │
│ - Determines needed nodes (prompt, agent, calc)  │
│ - Designs connections                            │
│ - Generates FlowSpec with structured outputs     │
└──────────────┬───────────────────────────────────┘
               │
               ▼ FlowSpec (Pydantic Model)
               │
┌──────────────┴───────────────────────────────────┐
│ Step 2: Flow Generation (build_flow_from_spec)   │
│ - Create node templates                          │
│ - Configure prompts and agents                   │
│ - Generate edges with proper handles             │
│ - Assemble complete Langflow JSON                │
└──────────────┬───────────────────────────────────┘
               │
               ▼ Langflow JSON
               │
┌──────────────┴───────────────────────────────────┐
│ Step 3: Persistence (save to file)               │
│ - Save to generated_flows/name_timestamp.json    │
│ - Enables debugging and inspection               │
└──────────────┬───────────────────────────────────┘
               │
               ▼ Saved JSON File
               │
┌──────────────┴───────────────────────────────────┐
│ Step 4: Deployment (POST to Langflow API)        │
│ - Upload to http://localhost:7860/api/v1/flows/  │
│ - Langflow validates and creates flow            │
│ - Returns flow ID                                │
└──────────────┬───────────────────────────────────┘
               │
               ▼
        Flow Ready in Langflow UI
```

---

## Technical Challenges & Solutions

### Challenge 1: OpenAI Structured Output Schema Validation

**Problem**: OpenAI's structured output API has strict schema requirements that standard Pydantic models don't automatically satisfy.

**Errors Encountered**:
- "Extra required key 'field_values' supplied" - for fields with defaults
- "Array schema missing items" - for tuple types
- "default_factory not supported" - for dict fields with factories

**Solution**:
- Changed all fields with defaults to `Optional[T]` types
- Replaced `tuple[int, int]` with separate `width: Optional[int]` and `height: Optional[int]`
- Changed `dict = Field(default_factory=dict)` to `Optional[dict] = None`
- Added fallback logic: `value = spec.value or default`

### Challenge 2: Langflow Edge Format

**Problem**: Initially generated edges were rejected with warnings: "Some connections were removed because they were invalid"

**Investigation**:
1. Saved generated flows to disk for inspection
2. Compared with working example flows
3. Discovered edge IDs must include full encoded handle data

**Solution**:
- Changed edge ID from simple `reactflow__edge-{source}-{target}`
- To complex format with handles: `reactflow__edge-{source}{encoded_source_handle}-{target}{encoded_target_handle}`
- Encoded handles use `œ` instead of quotes: `{œdataTypeœ: œPromptœ, ...}`

### Challenge 3: Node Template Complexity

**Problem**: Langflow nodes have 50-100 fields with nested structures, making manual JSON construction error-prone.

**Solution**:
- Extracted actual working nodes from Langflow exports
- Created factory functions that encapsulate complexity
- Exposed only essential parameters (template_text, system_prompt, etc.)
- Keep full Langflow structure internal to templates

---

## Key Design Patterns

### 1. Separation of Concerns

- **Planning** (LLM): What nodes and connections are needed?
- **Generation** (Code): How to create valid Langflow JSON?
- **Orchestration** (Agent): When to call each component?

### 2. Schema-First Design

All data structures defined as Pydantic models:
- Type safety and validation
- OpenAI structured output compatibility
- Self-documenting interfaces

### 3. Template Pattern

Node templates hide complexity:
- Factory functions for each node type
- Consistent interface across node types
- Easy to add new node types

### 4. Builder Pattern

FlowBuilder assembles flows incrementally:
- Add nodes one at a time
- Create edges with validation
- Build final JSON structure

---

## Integration Points

### OpenAI API
- **Endpoint**: `beta.chat.completions.parse`
- **Model**: GPT-4o
- **Purpose**: Generate flow specifications with guaranteed schema compliance
- **Configuration**: Temperature 0.1 for deterministic outputs

### Langflow API
- **Endpoint**: `POST /api/v1/flows/`
- **Authentication**: `x-api-key` header
- **Request**: Complete flow JSON
- **Response**: Flow ID and validation status

### Langfuse (Observability)
- **Purpose**: Track LLM calls and performance
- **Integration**: Automatic via OpenAI SDK integration
- **Benefits**: Debugging, cost tracking, quality monitoring

---

## Example: SaaS Pricing Calculator Flow

**User Request**: 
> "Create a SaaS Pricing Calculator that computes monthly subscription prices based on infrastructure costs, support costs, development costs, desired profit margin, and estimated number of subscribers."

**Generated Flow**:

1. **Note Node**: Documentation explaining the flow purpose
2. **Calculator Node**: Tool for arithmetic operations
3. **Prompt Node**: 
   - Template with 5 input fields (costs, margin, subscribers)
   - Custom fields for dynamic inputs
   - Formatted instruction text
4. **Agent Node**:
   - System prompt with step-by-step calculation instructions
   - Connected to Calculator tool
   - Temperature 0.1 for consistent results
5. **Chat Output Node**: Displays calculated price

**Connections**:
- Calculator → Agent (tool connection)
- Prompt → Agent (input connection)
- Agent → Chat Output (result connection)

**Result**: Fully functional flow created in ~3 seconds with zero manual intervention.

---

## Future Enhancements

### Short Term
1. **More Node Types**: Add support for RAG components, custom tools, conditional logic
2. **Flow Validation**: Pre-validate flows before posting to catch issues earlier
3. **Error Recovery**: Auto-fix common issues in generated flows
4. **Template Library**: Pre-built flow templates for common patterns

### Medium Term
1. **Multi-Agent Flows**: Support for complex workflows with multiple agents
2. **Dynamic Tool Creation**: Generate custom tools based on requirements
3. **Flow Optimization**: Analyze and improve generated flows automatically
4. **Version Control**: Track flow changes and iterations

### Long Term
1. **Flow Modification**: Update existing flows based on change requests
2. **Flow Composition**: Combine multiple flows into larger systems
3. **Auto-Testing**: Generate test cases for flows automatically
4. **Performance Tuning**: Optimize flows for speed and cost

---

## Deployment Considerations

### Local Development
- Langflow running on `localhost:7860`
- OpenAI API key in environment
- Python 3.11+ with uv package manager

### Production
- Secure Langflow instance with proper authentication
- API key rotation and management
- Flow versioning and rollback capability
- Monitoring and alerting for flow failures
- Rate limiting and cost controls

### Monitoring
- Langfuse for LLM observability
- Langflow logs for flow execution
- Custom metrics for flow creation success rates
- Cost tracking per flow generation

---

## Conclusion

This system demonstrates the power of LLM-driven software generation. By combining:
- **Structured outputs** for reliable LLM responses
- **Template patterns** for managing complexity
- **Proper abstraction layers** for maintainability

We've created a system that can generate complex, production-ready Langflow workflows from simple natural language descriptions. The key insight is that LLMs excel at high-level design decisions, while traditional code handles the low-level details of JSON structure and API compatibility.

---

## References

- **OpenAI Structured Outputs**: https://platform.openai.com/docs/guides/structured-outputs
- **Langflow Documentation**: https://docs.langflow.org/
- **Pydantic v2**: https://docs.pydantic.dev/latest/
- **OpenAI Agents SDK**: https://github.com/openai/openai-agents-sdk
