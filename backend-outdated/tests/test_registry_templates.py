"""Test script to verify registry stores raw templates"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.langflow.node_library.registry import ComponentRegistry


async def test_raw_templates():
    """Test that registry stores complete raw templates"""

    registry = ComponentRegistry()

    print("🔄 Initializing registry with fresh data...")
    success = await registry.initialize(
        langflow_url="http://localhost:7860", use_cache=False, force_refresh=True
    )

    if not success:
        print("❌ Failed to initialize registry")
        return False

    # Test ChatInput component
    print("\n📋 Testing ChatInput component...")
    chat_input = registry.get_component("ChatInput")

    if not chat_input:
        print("❌ ChatInput not found in registry")
        return False

    print(f"✅ Found ChatInput: {chat_input.display_name}")
    print(f"   Category: {chat_input.category}")
    print(f"   Inputs: {len(chat_input.inputs)}")
    print(f"   Outputs: {len(chat_input.outputs)}")

    if chat_input.raw_template is None:
        print("❌ raw_template is None!")
        return False

    print(f"✅ Has raw_template with keys: {list(chat_input.raw_template.keys())}")

    # Check for template
    if "template" not in chat_input.raw_template:
        print("❌ raw_template missing 'template' key")
        return False

    template = chat_input.raw_template["template"]
    print(f"   Template fields: {list(template.keys())}")

    # Check for code field
    if "code" not in template:
        print("❌ template missing 'code' field!")
        return False

    code_value = template["code"].get("value", "")
    code_lines = len(code_value.split("\n"))
    print(f"✅ Has 'code' field with {code_lines} lines")

    # Test Prompt component (using Prompt Template which is what's available)
    print("\n📋 Testing Prompt Template component...")
    prompt = registry.get_component("Prompt Template")

    if not prompt:
        print("❌ Prompt Template not found in registry")
        return False

    print(f"✅ Found Prompt Template: {prompt.display_name}")

    if prompt.raw_template and "template" in prompt.raw_template:
        prompt_template = prompt.raw_template["template"]
        if "code" in prompt_template:
            prompt_code_lines = len(prompt_template["code"].get("value", "").split("\n"))
            print(f"✅ Prompt Template has 'code' field with {prompt_code_lines} lines")
        else:
            print("❌ Prompt Template template missing 'code' field!")
            return False
    else:
        print("❌ Prompt Template missing raw_template or template!")
        return False

    # Test ChatOutput component
    print("\n📋 Testing ChatOutput component...")
    chat_output = registry.get_component("ChatOutput")

    if not chat_output:
        print("❌ ChatOutput not found in registry")
        return False

    print(f"✅ Found ChatOutput: {chat_output.display_name}")

    if chat_output.raw_template and "template" in chat_output.raw_template:
        output_template = chat_output.raw_template["template"]
        if "code" in output_template:
            output_code_lines = len(output_template["code"].get("value", "").split("\n"))
            print(f"✅ ChatOutput has 'code' field with {output_code_lines} lines")
        else:
            print("❌ ChatOutput template missing 'code' field!")
            return False
    else:
        print("❌ ChatOutput missing raw_template or template!")
        return False

    print("\n✅ All tests passed! Registry correctly stores raw templates.")
    return True


if __name__ == "__main__":
    result = asyncio.run(test_raw_templates())
    sys.exit(0 if result else 1)
