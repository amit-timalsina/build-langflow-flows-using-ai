# Flow Architecture Analysis: Market Research Flow

## Critical Finding

The LLM is generating **completely wrong flow architecture** for the Market Research flow.

## Manual Flow (Correct Architecture)

```
ChatInput ──┐
            ├──> Agent ──> StructuredOutput ──> Parser ──> ChatOutput
Tavily ─────┘              ↑
(as Tool)                  │
                    LanguageModel
```

### Key Components:
1. **Agent** - Central orchestrator that uses tools
2. **TavilySearchComponent** - Configured as a TOOL (not data source)
   - `selected_output`: `"component_as_tool"`
   - `tool_mode`: `true`
3. **LanguageModelComponent** - Powers the StructuredOutput
4. **StructuredOutput** - Formats Agent's response
5. **Parser** - Converts structured data to text
6. **ChatOutput** - Final output

### Edge Connections (Manual):
```
ChatInput.message → Agent.input_value
TavilySearchComponent.component_as_tool → Agent.tools
Agent.response → StructuredOutput.input_value
LanguageModelComponent.model_output → StructuredOutput.llm
StructuredOutput.structured_output → parser.input_data
parser.parsed_text → ChatOutput.input_value
```

## Generated Flow (Wrong Architecture)

```
ChatInput → Tavily → DataToDataFrame → ParseDataFrame → StructuredOutput → ParseData → ChatOutput
                                                              ↑
                                                        OpenAIModel
```

### Problems:
1. ❌ **No Agent component** - Missing the central orchestrator
2. ❌ **Tavily not in tool mode** - Using `dataframe` output instead of `component_as_tool`
3. ❌ **Linear pipeline** - Direct data flow instead of agent-based orchestration
4. ❌ **Wrong connections** - ChatInput connected to Tavily's API key field!
5. ❌ **Extra unnecessary components** - DataToDataFrame, ParseDataFrame not needed

### Edge Connections (Generated - All Wrong):
```
ChatInput.message → TavilySearchComponent.api_key  ❌ (Wrong field!)
TavilySearchComponent.dataframe → DataToDataFrame.data_list
DataToDataFrame.dataframe → ParseDataFrame.sep  ❌ (Wrong field!)
ParseDataFrame.text → StructuredOutput.input_value
OpenAIModel.text_output → StructuredOutput.input_value  ❌ (Duplicate!)
StructuredOutput.structured_output → ParseData.sep  ❌ (Wrong field!)
ParseData.text → ChatOutput.data_template  ❌ (Wrong field!)
```

## Root Cause

The LLM doesn't understand that:
1. **Tavily should be used as a TOOL by an Agent**, not as a direct data source
2. **Agent components orchestrate tool usage**, they don't just pass data
3. **Tool mode** is a special configuration where components become callable tools

## Required Fixes

### 1. Update Planner Agent Instructions
The Planner needs to understand:
- When to use Agent + Tools pattern
- That search components should be tools, not data sources
- The difference between direct data flow and agent orchestration

### 2. Update Flow Generator Agent Instructions
The Flow Generator needs to:
- Recognize when to create Agent nodes
- Know how to configure components in tool mode
- Understand the correct edge patterns for agent flows

### 3. Update Node Builder
Need to support:
- Setting `tool_mode: true` on components
- Setting `selected_output: "component_as_tool"` for tool outputs
- Creating Agent nodes with proper configuration

### 4. Update Edge Builder
The automatic edge connection logic needs to:
- Recognize Tool → Agent.tools connections
- Not connect to wrong fields (api_key, sep, data_template, etc.)
- Understand agent flow patterns

## Example: Correct Market Research Flow Spec

```python
FlowSpec(
    name="Market Research",
    description="...",
    nodes=[
        ChatInputNodeSpec(),
        NoteNodeSpec(content="..."),
        GenericNodeSpec(
            component_name="TavilySearchComponent",
            field_values={
                "api_key": "TAVILY_API_KEY",
                "search_depth": "advanced",
                "max_results": 5,
            },
            tool_mode=True,  # NEW: Enable tool mode
            selected_output="component_as_tool",  # NEW: Use tool output
        ),
        GenericNodeSpec(
            component_name="Agent",
            field_values={
                "system_prompt": "You are a research assistant...",
                "model_name": "gpt-4.1",
            }
        ),
        GenericNodeSpec(
            component_name="LanguageModelComponent",
            field_values={
                "model_name": "gpt-4.1",
                "temperature": 0.1,
            }
        ),
        GenericNodeSpec(
            component_name="StructuredOutput",
            field_values={
                "schema_name": "CompanyProfile",
                "output_schema": [...],
            }
        ),
        GenericNodeSpec(
            component_name="parser",
            field_values={
                "pattern": "...",
            }
        ),
        ChatOutputNodeSpec(),
    ],
    edges=[
        EdgeSpec(source_node_index=0, target_node_index=3),  # ChatInput → Agent
        EdgeSpec(source_node_index=2, target_node_index=3),  # Tavily → Agent.tools
        EdgeSpec(source_node_index=3, target_node_index=5),  # Agent → StructuredOutput
        EdgeSpec(source_node_index=4, target_node_index=5),  # LLM → StructuredOutput.llm
        EdgeSpec(source_node_index=5, target_node_index=6),  # StructuredOutput → parser
        EdgeSpec(source_node_index=6, target_node_index=7),  # parser → ChatOutput
    ]
)
```

## Action Items

1. ✅ **Document the issue** (this file)
2. ⏳ **Add `tool_mode` and `selected_output` to GenericNodeSpec**
3. ⏳ **Update Planner Agent to recognize agent+tool patterns**
4. ⏳ **Update Flow Generator to create agent flows correctly**
5. ⏳ **Update node builder to support tool mode**
6. ⏳ **Update edge builder to handle agent connections**
7. ⏳ **Test with Market Research flow again**

## Conclusion

The current implementation generates **linear data pipelines** when it should generate **agent-orchestrated tool flows**. This is a fundamental architectural misunderstanding that needs to be fixed in:
1. LLM prompts (Planner & Flow Generator)
2. Schema (GenericNodeSpec needs tool_mode support)
3. Node builder (must support tool mode configuration)
4. Edge builder (must understand agent connection patterns)

