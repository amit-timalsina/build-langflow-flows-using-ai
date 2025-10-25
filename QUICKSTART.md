# Langflow Flow Builder - Quick Start Guide

## Prerequisites

- Node.js 20+
- Python 3.11+
- uv (Python package manager)
- OpenAI API key
- Langflow running on http://localhost:7860

## Setup & Run

### 1. Backend

```bash
cd backend

# Install dependencies (already done)
uv sync

# Set environment variables (already in .env)
export OPENAI_API_KEY="your-key-here"

# Start the server
uv run uvicorn app.main:app --reload --port 8000
```

Backend will be available at: http://localhost:8000

### 2. Frontend

```bash
cd frontend

# Install dependencies (already done)
npm install --legacy-peer-deps

# Set environment variable (already in .env)
export VITE_CHATKIT_API_DOMAIN_KEY="domain_pk_local_dev"

# Start the dev server
npm run dev
```

Frontend will be available at: http://localhost:5170

### 3. Access the Application

Open your browser and navigate to: **http://localhost:5170**

You should see:
- A welcome screen with "Welcome to Langflow Flow Builder! 🚀"
- Starter prompts:
  - "Create a simple chatbot"
  - "Build a calculator with tools"
  - "Create a data processing flow"
  - "Make a customer support agent"

## Usage

### Creating Your First Flow

1. Click on a starter prompt or type your own description
2. Example: "Create a simple chatbot that answers questions about Python"
3. The system will:
   - Generate a plan
   - Create the FlowSpec
   - Validate the flow
   - Push to Langflow
   - Test the flow
   - Show results

### Refining Flows

After creating a flow, you can refine it:
- "Change the model to GPT-4o"
- "Add a calculator tool"
- "Make the system prompt more technical"
- "Add error handling"

### Testing Flows

- The system automatically tests flows after creation
- You can manually test with: "Test the flow with input: 'Hello world'"
- Results are shown in a widget with execution time and output

## Troubleshooting

### Backend Issues

If backend fails to start:
1. Check if port 8000 is available
2. Verify OPENAI_API_KEY is set
3. Check logs for specific errors

### Frontend Issues

If frontend shows blank screen:
1. Check browser console for errors
2. Verify VITE_CHATKIT_API_DOMAIN_KEY is set
3. Ensure backend is running on port 8000

### Langflow Connection Issues

If flows fail to create:
1. Verify Langflow is running on http://localhost:7860
2. Check Langflow API key in backend/.env
3. Test Langflow API: `curl http://localhost:7860/api/v1/health`

## Current Status

✅ Backend running on port 8000
✅ Frontend running on port 5170
✅ ChatKit properly configured
✅ All errors fixed
✅ Ready for flow creation

## Next Steps

1. Try creating a simple chatbot
2. Test multi-turn refinement
3. Explore different flow types
4. Test error handling and retry logic

For more detailed usage instructions, see [USAGE.md](./USAGE.md)
For architecture details, see [README.md](./README.md)
