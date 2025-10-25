# Langflow Flow Builder - Usage Guide

This guide explains how to use the Langflow Flow Builder to create, modify, and test flows through natural language conversation.

## Getting Started

### 1. Start the Application

**Backend:**
```bash
cd backend
uv run uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm run dev
```

**Langflow:**
Ensure Langflow is running on `http://localhost:7860`

### 2. Open the Interface

Navigate to `http://localhost:5170` in your browser.

## Basic Usage

### Creating Your First Flow

1. **Start a conversation** by typing your requirements
2. **Describe what you want** in natural language
3. **Watch the progress** as the system creates your flow
4. **Test the flow** when creation is complete

### Example Conversations

#### Simple Chatbot
```
You: "Create a simple chatbot that can answer questions about programming"

Assistant: I'll create a simple chatbot for you. Let me build a flow with an OpenAI model that can answer programming questions.

[FlowStatusWidget shows: Creating flow...]
[FlowTestResultWidget shows: Test successful!]
[FlowDetailsWidget shows: Flow created with 4 nodes, 3 edges]
```

#### Calculator Flow
```
You: "I need a calculator that can do math operations"

Assistant: I'll create a calculator flow with an AI agent that can use the Calculator tool for math operations.

[FlowStatusWidget shows: Creating flow...]
[FlowTestResultWidget shows: Test successful!]
```

#### Data Processing Flow
```
You: "Create a flow that processes CSV files and extracts insights"

Assistant: I'll create a data processing flow with file handling and analysis capabilities.

[FlowStatusWidget shows: Creating flow...]
[FlowTestResultWidget shows: Test successful!]
```

## Advanced Usage

### Modifying Existing Flows

#### Change Model
```
You: "Change the model to GPT-4o"

Assistant: I'll update your flow to use GPT-4o instead of the current model.

[FlowStatusWidget shows: Updating flow...]
[FlowTestResultWidget shows: Test successful with new model!]
```

#### Add Tools
```
You: "Add a calculator tool to the flow"

Assistant: I'll add the Calculator tool to your existing flow.

[FlowStatusWidget shows: Updating flow...]
[FlowTestResultWidget shows: Test successful with calculator!]
```

#### Modify Prompts
```
You: "Make the system prompt more focused on technical writing"

Assistant: I'll update the system prompt to focus on technical writing.

[FlowStatusWidget shows: Updating flow...]
[FlowTestResultWidget shows: Test successful with updated prompt!]
```

### Testing Flows

#### Test with Custom Input
```
You: "Test the flow with this input: 'What is machine learning?'"

Assistant: I'll test your flow with that input.

[FlowTestResultWidget shows: Input: "What is machine learning?", Output: "Machine learning is...", Success: true]
```

#### Test Performance
```
You: "Test the flow performance"

Assistant: I'll run a performance test on your flow.

[FlowTestResultWidget shows: Execution time: 1.2s, Success: true]
```

## Widget Reference

### FlowStatusWidget

Shows the current status of flow creation/updates:

- **Status**: creating, validating, retrying, success, failed
- **Flow Name**: Name of the current flow
- **Flow ID**: Langflow flow ID
- **Node/Edge Count**: Flow complexity metrics
- **Actions**: Test Flow, View in Langflow, Start New

### FlowTestResultWidget

Displays test execution results:

- **Test Input**: Input message used for testing
- **Test Output**: Response from the flow
- **Execution Time**: How long the test took
- **Success Status**: Whether the test passed
- **Langflow Link**: Direct link to view in Langflow

### ValidationErrorWidget

Shows validation errors and warnings:

- **Error List**: Detailed error messages
- **Warning List**: Suggestions for improvement
- **Technical Details**: Debug information
- **Retry Options**: Attempt to fix errors

### FlowDetailsWidget

Provides complete flow information:

- **Flow Metadata**: Name, description, ID
- **Node Details**: All nodes with configurations
- **Edge Details**: All connections between nodes
- **Langflow Link**: Direct access to Langflow UI

## Conversation Patterns

### Flow Creation Patterns

#### Simple Requests
```
"Create a chatbot"
"Build a calculator"
"Make a data processor"
```

#### Detailed Requirements
```
"Create a chatbot that specializes in Python programming and can write code examples"
"Build a calculator that can handle complex mathematical expressions"
"Make a data processor that can analyze CSV files and generate reports"
```

#### Specific Configurations
```
"Create a chatbot using GPT-4o with temperature 0.3"
"Build a calculator with a custom system prompt for math tutoring"
"Make a data processor with file upload capabilities"
```

### Flow Modification Patterns

#### Model Changes
```
"Change to GPT-4o"
"Use a different model"
"Switch to GPT-4o-mini"
```

#### Tool Addition
```
"Add a calculator tool"
"Include file processing"
"Add web search capabilities"
```

#### Prompt Updates
```
"Make it more technical"
"Focus on beginners"
"Add code examples"
```

### Testing Patterns

#### Basic Testing
```
"Test the flow"
"Run a test"
"Try it out"
```

#### Custom Testing
```
"Test with: 'Hello world'"
"Try this input: 'Calculate 2+2'"
"Test with a complex query"
```

#### Performance Testing
```
"Check the performance"
"Test the speed"
"Run a benchmark"
```

## Error Handling

### Validation Errors

When validation fails, you'll see:

1. **Error Widget**: Lists all validation errors
2. **Technical Details**: Debug information for developers
3. **Retry Options**: Automatic retry attempts
4. **Manual Fixes**: Suggestions for manual correction

### API Errors

When Langflow API fails:

1. **Connection Issues**: Check Langflow is running
2. **Authentication**: Verify API keys
3. **CORS Issues**: Check Langflow configuration
4. **Rate Limits**: Wait and retry

### Flow Errors

When flow execution fails:

1. **Test Results**: Shows error messages
2. **Debug Info**: Technical details
3. **Langflow Link**: Direct access to debug
4. **Retry Options**: Attempt to fix

## Best Practices

### Flow Design

1. **Start Simple**: Begin with basic flows
2. **Add Complexity**: Gradually add features
3. **Test Frequently**: Test after each change
4. **Document Changes**: Keep track of modifications

### Conversation

1. **Be Specific**: Provide clear requirements
2. **Ask Questions**: Clarify ambiguous requests
3. **Iterate**: Refine flows based on results
4. **Test Thoroughly**: Verify functionality

### Troubleshooting

1. **Check Logs**: Review backend logs
2. **Verify Setup**: Ensure all services running
3. **Test Components**: Verify individual parts
4. **Ask for Help**: Use the assistant for guidance

## Tips and Tricks

### Effective Prompts

- **Be Descriptive**: "Create a chatbot for customer support" vs "Create a chatbot"
- **Specify Requirements**: "Use GPT-4o with temperature 0.1"
- **Include Examples**: "Like a calculator but for statistics"
- **Mention Use Cases**: "For analyzing sales data"

### Flow Optimization

- **Start with Core**: Build essential functionality first
- **Add Features**: Gradually add complexity
- **Test Each Step**: Verify functionality
- **Optimize Performance**: Monitor execution time

### Debugging

- **Use Test Results**: Check execution output
- **Review Validation**: Fix errors systematically
- **Check Langflow**: Use the UI for debugging
- **Ask the Assistant**: Get help with issues

## Examples

### Complete Flow Creation

```
You: "Create a customer support chatbot that can handle common questions and escalate complex issues"

Assistant: I'll create a customer support chatbot with escalation capabilities.

[FlowStatusWidget: Creating flow...]
[FlowTestResultWidget: Test successful!]
[FlowDetailsWidget: Flow created with 6 nodes, 5 edges]

You: "Test it with a common question"

Assistant: I'll test your customer support chatbot.

[FlowTestResultWidget: Input: "How do I reset my password?", Output: "To reset your password...", Success: true]

You: "Now test with a complex technical issue"

Assistant: I'll test with a complex technical issue.

[FlowTestResultWidget: Input: "My database is corrupted and I need to recover data", Output: "This is a complex technical issue. I'll escalate this to our technical team...", Success: true]
```

### Flow Modification

```
You: "The chatbot is too formal. Make it more friendly"

Assistant: I'll update the system prompt to make the chatbot more friendly.

[FlowStatusWidget: Updating flow...]
[FlowTestResultWidget: Test successful with friendlier tone!]

You: "Add the ability to check order status"

Assistant: I'll add order status checking capability to your chatbot.

[FlowStatusWidget: Updating flow...]
[FlowTestResultWidget: Test successful with order status checking!]
```

This usage guide should help you get the most out of the Langflow Flow Builder. Start with simple flows and gradually work your way up to more complex workflows!
