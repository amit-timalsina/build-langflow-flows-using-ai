# Flow Generation Fix Summary

## Issue
Generated flows are failing with "Error while creating graph from payload: 'code'" errors.

## Root Cause
The flow pattern ChatInput → Prompt (with variables) → Agent is overly complex and causes validation issues.

## Recommended Fix
Simplify to match Langflow's basic_prompting.json pattern:

### Current Pattern (Broken)
```
ChatInput → Prompt{user_input} → Agent → ChatOutput
```
Problems:
- Requires dynamic field creation in Prompt
- Complex edge connections
- More points of failure

### Recommended Pattern (Working)
```
ChatInput → Agent → ChatOutput
(Optional: Prompt → Agent.system_message for instructions)
```

Benefits:
- Matches official Langflow examples
- Simpler validation
- Direct user input to agent
- Prompt used only for system instructions (cleaner)

## Alternative: Use LanguageModel Instead of Agent

Based on basic_prompting.json, the simplest working pattern is:
```
ChatInput → LanguageModel → ChatOutput
Prompt → LanguageModel.system_message (for instructions)
```

This is cleaner because:
1. LanguageModel is simpler than Agent (no tools, less config)
2. Matches the official example exactly
3. Well-tested pattern

## Next Steps
1. Add LanguageModelNodeSpec to schemas
2. Add LanguageModelNode template
3. Update planner to use this simpler pattern for basic chatbots
4. Keep Agent pattern for tool-using workflows only
