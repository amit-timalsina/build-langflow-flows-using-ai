"""Test script to verify node building from registry"""

import asyncio
import json
import sys
from pathlib import Path

# Add parent directory to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.langflow.node_builder import build_node_from_registry
from app.langflow.node_library.registry import ComponentRegistry


async def test_node_building():
    """Test building nodes from registry"""

    registry = ComponentRegistry()

    print("🔄 Initializing registry...")
    success = await registry.initialize(langflow_url="http://localhost:7860", use_cache=True)

    if not success:
        print("❌ Failed to initialize registry")
        return False

    # Test building ChatInput node
    print("\n📋 Building ChatInput node...")
    try:
        chat_input_node = build_node_from_registry(
            registry, "ChatInput", position=(100, 200), field_values={"input_value": "Hello"}
        )

        print(f"✅ Built ChatInput node with ID: {chat_input_node['id']}")
        print(f"   Type: {chat_input_node['data']['type']}")
        print(f"   Display name: {chat_input_node['data']['display_name']}")

        # Check for code field
        if "template" in chat_input_node["data"]["node"]:
            template = chat_input_node["data"]["node"]["template"]
            if "code" in template:
                code_lines = len(template["code"].get("value", "").split("\n"))
                print(f"✅ Has 'code' field with {code_lines} lines")
            else:
                print("❌ Missing 'code' field!")
                return False
        else:
            print("❌ Missing template!")
            return False

    except Exception as e:
        print(f"❌ Failed to build ChatInput node: {e}")
        return False

    # Test building ChatOutput node
    print("\n📋 Building ChatOutput node...")
    try:
        chat_output_node = build_node_from_registry(registry, "ChatOutput", position=(500, 200))

        print(f"✅ Built ChatOutput node with ID: {chat_output_node['id']}")

        # Check for code field
        if "template" in chat_output_node["data"]["node"]:
            template = chat_output_node["data"]["node"]["template"]
            if "code" in template:
                code_lines = len(template["code"].get("value", "").split("\n"))
                print(f"✅ Has 'code' field with {code_lines} lines")
            else:
                print("❌ Missing 'code' field!")
                return False
        else:
            print("❌ Missing template!")
            return False

    except Exception as e:
        print(f"❌ Failed to build ChatOutput node: {e}")
        return False

    # Save sample node to file for inspection
    output_file = backend_dir / "generated_flows" / "test_chat_input_node.json"
    output_file.parent.mkdir(exist_ok=True)
    with open(output_file, "w") as f:
        json.dump(chat_input_node, f, indent=2)
    print(f"\n💾 Saved ChatInput node to: {output_file}")

    print("\n✅ All node building tests passed!")
    return True


if __name__ == "__main__":
    result = asyncio.run(test_node_building())
    sys.exit(0 if result else 1)
