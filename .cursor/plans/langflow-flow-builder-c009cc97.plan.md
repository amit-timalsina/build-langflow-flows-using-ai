<!-- c009cc97-bdce-45f2-ac03-1f7357488b62 e533473c-d902-4c4c-a5e2-e5c1e08f38cb -->
# Langflow Flow Builder - ChatKit Integration Plan

## Overview

Transform the CLI-based Langflow flow generator into a conversational ChatKit application that allows users to create, refine, and test Langflow flows through natural language dialogue.

## Architecture Implementation

Based on the Excalidraw diagram, we'll implement a full multi-stage pipeline:

1. User conversation → Planning Context Creator
2. LLM Planner → generates Plan with component names
3. Flow Context Creator → prepares detailed context
4. LLM Flow Generator → generates FlowSpec
5. Validation → checks for errors
6. Retry Loop (if needed) → fixes errors automatically
7. FlowSpec → Langflow JSON conversion
8. Push to Langflow API (create or update)
9. Test execution with results

## Key Features

- Multi-turn conversational flow refinement
- Automatic validation and retry (up to 3 attempts)
- Flow state tracking (create once, update thereafter)
- Custom ChatKit widget for flow status
- Live test execution with results
- Technical error reporting for developers

## Project Structure Changes

### Phase 1: Reorganize Project Structure

Move existing code to preserve ChatKit examples:

- Rename `backend/` → `backend-outdated/`
- Rename `frontend/` → `frontend-outdated/`
- Create fresh `backend/` and `frontend/` directories
- Keep `examples/` intact as reference

### Phase 2: Backend Implementation

#### 2.1 Core Langflow Integration (reuse existing)

Copy and adapt from `backend-outdated/app/langflow/`:

- `schemas.py` - FlowSpec, Plan, validation schemas
- `node_library/` - Component registry and catalog
- `node_builder.py` - Node construction utilities
- `flow_builder.py` - Flow JSON assembly
- `flow_generator.py` - FlowSpec to JSON conversion

#### 2.2 Multi-Agent Pipeline

Create `backend/app/agents/`:

**`planning_context.py`** - Planning Context Creator

- Function to prepare planning context from conversation history
- Extract user requirements, previous attempts, clarifications
- Format component catalog for planner
- Return structured planning context

**`planner_agent.py`** - Planner Agent

- Agent that generates Plan (high-level component list)
- Uses conversation + planning context
- Outputs: Plan with component_names and plan_detail
- Model: GPT-5 with medium reasoning

**`flow_context.py`** - Flow Context Creator

- Prepares detailed context for flow generation
- Includes Plan + full component schemas for selected components
- Adds edge connection rules and examples
- Return structured flow context

**`flow_agent.py`** - Flow Generator Agent

- Agent that generates complete FlowSpec
- Uses flow context + conversation
- Outputs: FlowSpec with nodes and edges
- Model: GPT-5 with medium reasoning

**`validator.py`** - Flow Validator

- Validates FlowSpec structure
- Checks node indices, edge connections, required fields
- Returns ValidationResult with errors/warnings
- Deterministic (no LLM)

**`retry_agent.py`** - Retry Agent

- Agent that fixes validation errors
- Uses original FlowSpec + validation errors + flow context
- Outputs: Corrected FlowSpec
- Model: GPT-5 with high reasoning (for debugging)

**`orchestrator.py`** - Main Orchestrator

- Manages the full pipeline flow
- Handles conversation state and flow tracking
- Coordinates all agents in sequence
- Implements retry loop (max 3 attempts)
- Calls Langflow API (create or update)
- Executes test run and captures results

#### 2.3 Langflow API Integration

Create `backend/app/langflow_api.py`:

- `create_flow(flow_json)` - POST to `/api/v1/flows/`
- `update_flow(flow_id, flow_json)` - PATCH to `/api/v1/flows/{flow_id}`
- `run_flow(flow_id, inputs)` - POST to `/api/v1/run/{flow_id}`
- `get_flow(flow_id)` - GET flow details
- Retry logic with exponential backoff
- Error handling and response parsing

#### 2.4 Thread State Management

Create `backend/app/flow_state.py`:

- `FlowSessionState` - Pydantic model for tracking active flow
- `flow_id: str | None` - Current flow ID (None if not created)
- `flow_spec: FlowSpec | None` - Current FlowSpec
- `plan: Plan | None` - Current Plan
- `conversation_history: list[dict]` - Conversation context
- `validation_attempts: int` - Retry counter
- Store in thread metadata via MemoryStore
- Helper functions: `get_flow_state()`, `update_flow_state()`, `clear_flow_state()`

#### 2.5 ChatKit Server Integration

Create `backend/app/chat.py`:

- `FlowBuilderServer(ChatKitServer)` - Main ChatKit server
- Agent with instructions for flow building conversation
- Tools:
- `create_or_update_flow(description)` - Main flow creation/update tool
- `test_flow()` - Test current flow
- `start_new_flow()` - Clear state and start fresh
- `show_flow_details()` - Display current flow info
- Widget streaming for flow status
- Response formatting for technical errors

#### 2.6 Custom ChatKit Widgets

Create `backend/app/widgets.py`:

- `FlowStatusWidget` - Shows flow creation/update status
- Flow name, ID, node count, edge count
- Status: creating, validating, retrying, success, failed
- Action buttons: "Test Flow", "View in Langflow", "Start New"
- `FlowTestResultWidget` - Shows test execution results
- Input used, output received, execution time
- Success/failure status
- Link to flow in Langflow
- `ValidationErrorWidget` - Shows validation errors (if retry fails)
- List of errors with severity
- Technical details for debugging

#### 2.7 FastAPI Endpoints

Update `backend/app/main.py`:

- Keep existing `/chatkit` endpoint
- Add `/health` endpoint
- Add `/flow-state/{thread_id}` - Get current flow state (for debugging)

### Phase 3: Frontend Implementation

#### 3.1 Project Setup

Create new React + TypeScript + Vite project:

- Copy structure from `frontend-outdated/` or `examples/customer-support/frontend/`
- Install dependencies: `@openai/chatkit-react`, `tailwindcss`, etc.
- Configure Vite with ChatKit domain allowlist

#### 3.2 ChatKit Integration

Create `frontend/src/components/`:

**`ChatKitPanel.tsx`** - Main chat interface

- Integrate `@openai/chatkit-react`
- Handle widget rendering (flow status, test results, errors)
- Handle widget actions (test flow, view in Langflow, start new)
- Theme support (light/dark)

**`FlowStatusWidget.tsx`** - Custom widget for flow status

- Render flow creation/update progress
- Show flow metadata (name, nodes, edges)
- Action buttons with handlers
- Loading states and animations

**`FlowTestResultWidget.tsx`** - Test results display

- Show test input/output
- Execution time and status
- Link to Langflow UI
- Copy output button

**`ValidationErrorWidget.tsx`** - Error display

- List validation errors with severity badges
- Expandable technical details
- Retry button (triggers new attempt)

#### 3.3 Main Layout

**`Home.tsx`** - Main application layout

- Two-column layout: Chat (left) + Info panel (right)
- Info panel shows:
- Current flow details
- Recent flows list
- Quick actions (start new, view all flows)
- Theme toggle
- Responsive design

#### 3.4 Configuration

**`lib/config.ts`** - ChatKit configuration

- Backend URL: `http://localhost:8000/chatkit`
- Domain key from environment
- Widget renderers registration

### Phase 4: Agent Instructions & Prompts

#### 4.1 Planner Agent Instructions

Create comprehensive instructions for planning:

- Analyze user requirements from conversation
- Consider previous clarifications and refinements
- Select appropriate components from catalog
- Output Plan with component list and rationale
- Handle ambiguity by asking clarifying questions

#### 4.2 Flow Generator Agent Instructions

Create detailed instructions for flow generation:

- Use Plan to guide FlowSpec creation
- Follow connection rules strictly
- Include ChatInput for playground compatibility
- Add Note node with instructions
- Ensure single ChatOutput as final node
- Handle edge cases (tools, prompts, agents)

#### 4.3 Retry Agent Instructions

Create debugging-focused instructions:

- Analyze validation errors carefully
- Fix structural issues (indices, connections)
- Preserve user intent from original spec
- Explain fixes in reasoning output
- Don't introduce new errors

#### 4.4 Main Assistant Instructions

Create conversational instructions:

- Friendly, helpful tone for flow building
- Guide users through flow creation process
- Explain what's happening at each stage
- Handle refinement requests ("change X to Y")
- Suggest improvements when appropriate
- Explain technical errors in accessible way

### Phase 5: Testing & Refinement

#### 5.1 Unit Tests

- Test validator logic with valid/invalid FlowSpecs
- Test Langflow API client with mocked responses
- Test flow state management
- Test context creators (planning, flow, retry)

#### 5.2 Integration Tests

- Test full pipeline with sample requests
- Test multi-turn refinement scenarios
- Test retry loop with intentional errors
- Test flow update vs create logic

#### 5.3 End-to-End Tests

- Test complete user journeys:
- "Create a simple chatbot"
- "Create a calculator flow with tools"
- "Create a flow, then modify it"
- "Handle validation errors gracefully"

### Phase 6: Documentation

#### 6.1 README Updates

- Update root `README.md` with new architecture
- Document setup instructions for both backend and frontend
- Add environment variables needed
- Include Langflow setup instructions

#### 6.2 Code Documentation

- Docstrings for all agents and key functions
- Inline comments for complex logic
- Type hints throughout

#### 6.3 User Guide

Create `USAGE.md`:

- How to start a conversation
- Example prompts and flows
- How to refine flows
- How to test flows
- Troubleshooting common issues

## Implementation Order

1. Reorganize project structure (move to outdated)
2. Set up new backend with dependencies
3. Implement core schemas and validators
4. Implement context creators (planning, flow, retry)
5. Implement agents (planner, flow generator, retry)
6. Implement orchestrator with full pipeline
7. Implement Langflow API client
8. Implement flow state management
9. Implement ChatKit server and tools
10. Implement custom widgets (backend)
11. Set up new frontend project
12. Implement ChatKit panel and widget renderers
13. Implement main layout and UI
14. Test full pipeline end-to-end
15. Refine agent instructions based on testing
16. Add error handling and edge cases
17. Documentation and cleanup

## Key Technical Decisions

**State Management**: Store FlowSpec and flow_id in thread metadata to enable updates instead of recreating flows each time.

**Validation Strategy**: Run deterministic validation after flow generation, retry automatically up to 3 times with specialized retry agent.

**Multi-turn Refinement**: Track conversation history and current flow state, use Langflow update API to modify existing flows.

**Widget Design**: Custom widgets for flow status, test results, and errors to provide rich visual feedback.

**Error Handling**: Show technical errors to users (developers) but with context and suggestions.

**Component Catalog**: Use essential catalog (not all 291 components) to reduce token usage while covering common use cases.

## Success Criteria

- User can create a flow through natural conversation
- User can refine flow with "change X" requests
- Validation errors are caught and fixed automatically
- Flow is created/updated in Langflow successfully
- Test execution runs and shows results
- Multi-turn conversation maintains context
- Custom widgets render correctly
- Technical errors are displayed clearly
- Code is well-documented and maintainable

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