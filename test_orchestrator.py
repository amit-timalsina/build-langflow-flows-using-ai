"""Test script for the orchestrator directly."""

import asyncio
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

from app.orchestrator import FlowOrchestrator


async def test_simple_flow():
    """Test creating a simple chatbot flow."""
    print("=" * 60)
    print("Testing Orchestrator - Simple Chatbot Flow")
    print("=" * 60)

    orchestrator = FlowOrchestrator()

    # Test flow creation
    print("\n1. Creating flow...")
    try:
        result = await orchestrator.create_or_update_flow(
            thread_id="test-thread-123",
            user_description="Create a simple chatbot that answers questions using GPT-4",
            conversation_history=[],
        )

        print("\n2. Result:")
        print(f"   Success: {result.success}")
        print(f"   Flow ID: {result.flow_id}")

        if result.flow_spec:
            print(f"   Flow Name: {result.flow_spec.name}")
            print(f"   Nodes: {len(result.flow_spec.nodes)}")
            print(f"   Edges: {len(result.flow_spec.edges)}")

        if result.plan:
            print("\n3. Plan:")
            print(f"   Components: {', '.join(result.plan.component_names)}")
            print(f"   Detail: {result.plan.plan_detail[:100]}...")

        if result.validation_result:
            print("\n4. Validation:")
            print(f"   Valid: {result.validation_result.is_valid}")
            if result.validation_result.errors:
                print(f"   Errors: {len(result.validation_result.errors)}")
                for error in result.validation_result.errors[:3]:
                    print(f"     - {error}")

        if result.error_message:
            print(f"\n❌ Error: {result.error_message}")

        if result.success:
            print("\n✅ Flow created successfully!")
            if result.test_result:
                print(
                    f"   Test output: {result.test_result.get('output', 'N/A')[:100]}..."
                )
        else:
            print("\n❌ Flow creation failed")

    except Exception as e:
        print(f"\n❌ Exception: {type(e).__name__}: {e}")
        import traceback

        print("\nFull traceback:")
        traceback.print_exc()

    print("\n" + "=" * 60)


if __name__ == "__main__":
    asyncio.run(test_simple_flow())
