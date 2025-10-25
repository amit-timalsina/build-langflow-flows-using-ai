# Langflow API Key Configuration

## Issue

When running generated flows, Langflow returns error:
```
Error code: 401 - {'error': {'message': 'Incorrect API key provided: dummy. ...
```

This happens because the OpenAI components in the generated flow reference a variable called `OPENAI_API_KEY`, but Langflow doesn't have this variable configured.

## Solution

You need to configure the `OPENAI_API_KEY` variable in Langflow. There are two ways to do this:

### Option 1: Set via Langflow UI (Recommended)

1. Open Langflow UI: http://localhost:7860
2. Click on your profile/settings (top right)
3. Go to "Settings" → "Global Variables"
4. Click "Add Variable"
5. Name: `OPENAI_API_KEY`
6. Value: Your actual OpenAI API key (starts with `sk-`)
7. Type: Secret
8. Save

### Option 2: Set via API

```bash
curl -X POST http://localhost:7860/api/v1/variables \
  -H "x-api-key: $LANGFLOW_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "OPENAI_API_KEY",
    "value": "sk-your-actual-openai-key-here",
    "type": "Secret"
  }'
```

### Option 3: Use Environment Variable (if Langflow supports it)

When starting Langflow, export the environment variable:

```bash
export OPENAI_API_KEY="sk-your-actual-key-here"
langflow run --port 7860
```

## Verification

After setting up the variable, test a flow:

```bash
curl -X POST \
  -H "x-api-key: $LANGFLOW_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"input_value": "Hello", "output_type": "chat", "input_type": "chat"}' \
  http://localhost:7860/api/v1/run/YOUR_FLOW_ID
```

You should get a proper response instead of a 401 error.

## Why This Happens

Our flow generator creates OpenAI nodes with `api_key` set to `"OPENAI_API_KEY"`. This is the standard way to reference global variables in Langflow. The value `"OPENAI_API_KEY"` tells Langflow to look up a variable with that name in its variable store.

If Langflow doesn't find the variable, it might use a default/dummy value, which causes the 401 error.

## Alternative: Hardcode API Key (Not Recommended)

If you want to bypass the variable system, you can modify the flow generator to hardcode the API key:

```python
# In backend/app/langflow/flow_generator.py
field_values = {
    "system_message": node_spec.system_message or "",
    "model_name": node_spec.model_name or "gpt-4o-mini",
    "temperature": node_spec.temperature or 0.1,
    "api_key": os.getenv("OPENAI_API_KEY"),  # Use actual key
}
```

**Warning**: This is less secure as the API key will be stored in plain text in the flow JSON.

## Current Status

The flow generator has been updated to NOT override the `api_key` field, letting Langflow use its default value (`"OPENAI_API_KEY"`). This means:

1. ✅ Flows are created with the correct variable reference
2. ⚠️ You need to configure the variable in Langflow
3. ✅ Once configured, all flows will work automatically

## Next Steps

1. Configure `OPENAI_API_KEY` in Langflow (use Option 1 above)
2. Test an existing flow to verify it works
3. Create new flows - they should work automatically

