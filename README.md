# Langflow Flow Builder

A conversational ChatKit application for creating, modifying, and testing Langflow flows through natural language dialogue.

## Overview

This application transforms the CLI-based Langflow flow generator into a conversational interface that allows users to:

- **Create flows** through natural language descriptions
- **Modify existing flows** with refinement requests
- **Test flows** with live execution and results
- **View flow details** with rich visual feedback
- **Handle errors** with automatic retry and user guidance

## Architecture

The application implements a multi-stage pipeline based on the architecture diagram:

1. **User Conversation** → Planning Context Creator
2. **LLM Planner** → generates Plan with component names
3. **Flow Context Creator** → prepares detailed context
4. **LLM Flow Generator** → generates FlowSpec
5. **Validation** → checks for errors
6. **Retry Loop** (if needed) → fixes errors automatically
7. **FlowSpec → Langflow JSON** → converts to deployable format
8. **Push to Langflow API** → creates or updates flow
9. **Test Execution** → runs flow and shows results

## Key Features

- **Multi-turn conversational flow refinement**
- **Automatic validation and retry** (up to 3 attempts)
- **Flow state tracking** (create once, update thereafter)
- **Custom ChatKit widgets** for rich visual feedback
- **Live test execution** with results
- **Technical error reporting** for developers

## Project Structure

```
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── agents/            # Multi-agent system
│   │   │   ├── planner_agent.py
│   │   │   ├── flow_agent.py
│   │   │   ├── retry_agent.py
│   │   │   ├── planning_context.py
│   │   │   ├── flow_context.py
│   │   │   └── retry_context.py
│   │   ├── langflow/          # Langflow integration
│   │   │   ├── schemas.py
│   │   │   ├── validator.py
│   │   │   ├── flow_builder.py
│   │   │   └── node_library/
│   │   ├── chat.py            # ChatKit server
│   │   ├── orchestrator.py    # Main pipeline orchestrator
│   │   ├── flow_state.py      # State management
│   │   ├── langflow_api.py    # Langflow API client
│   │   └── widgets.py         # Custom widgets
│   └── pyproject.toml
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatKitPanel.tsx
│   │   │   ├── FlowInfoPanel.tsx
│   │   │   └── Home.tsx
│   │   ├── hooks/
│   │   ├── lib/
│   │   └── main.tsx
│   └── package.json
├── backend-outdated/          # Original backend (preserved)
├── frontend-outdated/         # Original frontend (preserved)
└── examples/                  # ChatKit examples (preserved)
```

## Prerequisites

- **Node.js 20+**
- **Python 3.11+**
- **uv** (recommended) or `pip`
- **OpenAI API key** exported as `OPENAI_API_KEY`
- **ChatKit domain key** exported as `VITE_CHATKIT_API_DOMAIN_KEY`
- **Langflow instance** running on `http://localhost:7860`

## Setup Instructions

### 1. Backend Setup

```bash
cd backend

# Create .env file with your API keys
cat > .env << EOF
OPENAI_API_KEY=sk-proj-...
VITE_CHATKIT_API_DOMAIN_KEY=domain_pk_local_dev
LANGFLOW_API_KEY=sk-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_HOST=https://cloud.langfuse.com
EOF

# Install dependencies and run
uv sync
uv run uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.

### 2. Frontend Setup

```bash
cd frontend
npm install
export VITE_CHATKIT_API_DOMAIN_KEY="domain_pk_local_dev"
npm run dev
```

The frontend will be available at `http://localhost:5170`.

### 3. Langflow Setup

Ensure Langflow is running on `http://localhost:7860` with the API enabled.

## Usage

### Starting a Conversation

1. Open the frontend at `http://localhost:5170`
2. Start typing your flow requirements in the chat
3. The system will guide you through the creation process

### Example Conversations

**Simple Chatbot:**
```
User: "Create a simple chatbot that answers questions"
Assistant: [Creates flow with ChatInput → OpenAIModel → ChatOutput]
```

**Calculator Flow:**
```
User: "Create a calculator that can do math"
Assistant: [Creates flow with ChatInput → Agent → Calculator → ChatOutput]
```

**Flow Modification:**
```
User: "Change the model to GPT-4o"
Assistant: [Updates existing flow with new model]
```

### Widget Features

- **FlowStatusWidget**: Shows creation progress and flow metadata
- **FlowTestResultWidget**: Displays test execution results
- **ValidationErrorWidget**: Shows validation errors with technical details
- **FlowDetailsWidget**: Provides complete flow information

## Development

### Backend Development

The backend uses a multi-agent architecture:

- **Planner Agent**: Generates high-level plans
- **Flow Generator Agent**: Creates detailed FlowSpecs
- **Retry Agent**: Fixes validation errors
- **Orchestrator**: Coordinates the entire pipeline

### Frontend Development

The frontend uses React with ChatKit integration:

- **ChatKitPanel**: Main chat interface
- **FlowInfoPanel**: Flow status and actions
- **Custom Widgets**: Rich visual feedback

### Testing

```bash
# Backend tests
cd backend
uv run pytest

# Frontend tests
cd frontend
npm test
```

## Configuration

### Environment Variables

Create a `.env` file in the `backend/` directory with the following variables:

- `OPENAI_API_KEY`: OpenAI API key for agents (required)
- `VITE_CHATKIT_API_DOMAIN_KEY`: ChatKit domain key (required)
- `LANGFLOW_API_KEY`: Langflow API key for authentication (required if Langflow requires auth)
- `LANGFLOW_BASE_URL`: Langflow instance URL (optional, default: http://localhost:7860)

The application automatically loads these from the `.env` file at startup.

### Langflow Configuration

Ensure your Langflow instance has:
- API enabled
- CORS configured for localhost
- Authentication set up (if required)

## Troubleshooting

### Common Issues

1. **ChatKit Connection Failed**
   - Check `VITE_CHATKIT_API_DOMAIN_KEY` is set
   - Verify backend is running on port 8000

2. **Langflow API Errors**
   - Ensure Langflow is running on port 7860
   - Check API key configuration
   - Verify CORS settings

3. **Flow Creation Fails**
   - Check validation errors in the UI
   - Review Langflow logs
   - Verify component registry is loaded

### Debug Mode

Enable debug logging:

```bash
export LOG_LEVEL=DEBUG
uv run uvicorn app.main:app --reload --port 8000
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

For issues and questions:
- Check the troubleshooting section
- Review the code documentation
- Open an issue on GitHub