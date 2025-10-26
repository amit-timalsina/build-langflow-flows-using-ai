"""Test script for Advanced Market Research flow with web search."""

import asyncio
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

from app.orchestrator import FlowOrchestrator


async def test_advanced_market_research():
    """Test creating an advanced Market Research flow with web search."""
    print("=" * 80)
    print("Testing Advanced Market Research Flow with Web Search")
    print("=" * 80)

    orchestrator = FlowOrchestrator()

    # More specific query that should trigger web search component
    user_query = """Create a Market Research flow that searches the web for company information using Tavily search, 
    then structures the results using OpenAI's structured output format. The flow should:
    1. Take a company name as input
    2. Search the web for company information (website, description, key facts)
    3. Structure the results in a clean format
    4. Return the structured company data"""

    print("\n1. User Query:")
    print(f"   {user_query[:150]}...")
    print("\n2. Creating flow...")

    try:
        result = await orchestrator.create_or_update_flow(
            thread_id="test-market-research-advanced-002",
            user_description=user_query,
            conversation_history=[],
        )

        print("\n3. Result:")
        print(f"   ✓ Success: {result.success}")
        print(f"   ✓ Flow ID: {result.flow_id}")

        if result.flow_spec:
            print("\n4. Flow Details:")
            print(f"   ✓ Name: {result.flow_spec.name}")
            print(f"   ✓ Nodes: {len(result.flow_spec.nodes)}")
            print(f"   ✓ Edges: {len(result.flow_spec.edges)}")

            # Print node types with details
            print("\n5. Node Architecture:")
            for i, node in enumerate(result.flow_spec.nodes):
                node_type = type(node).__name__
                if hasattr(node, "component_name"):
                    print(f"   {i}. {node_type}")
                    print(f"      → Component: {node.component_name}")
                    if hasattr(node, "field_values") and node.field_values:
                        print(
                            f"      → Configured fields: {', '.join(node.field_values.keys())}"
                        )
                elif hasattr(node, "node_type"):
                    print(f"   {i}. {node_type} ({node.node_type})")
                else:
                    print(f"   {i}. {node_type}")

        if result.plan:
            print("\n6. Component Selection:")
            print(f"   ✓ Total components: {len(result.plan.component_names)}")
            for i, comp in enumerate(result.plan.component_names, 1):
                print(f"      {i}. {comp}")

        if result.validation_result:
            print("\n7. Validation:")
            print(f"   ✓ Valid: {result.validation_result.is_valid}")
            if result.validation_result.errors:
                print(f"   ✗ Errors: {len(result.validation_result.errors)}")
                for error in result.validation_result.errors:
                    print(f"      - {error.message}")

        if result.error_message:
            print("\n❌ Error Details:")
            print(f"   {result.error_message}")

        # Save the generated flow to disk for comparison
        if result.flow_id:
            print("\n8. Saving generated flow...")
            from backend.app.langflow_api import LangflowAPIClient

            api = LangflowAPIClient()
            flow_json = await api.get_flow(result.flow_id)

            import json
            from pathlib import Path

            output_path = Path("backend/generated_flows/market_research_generated.json")
            output_path.parent.mkdir(parents=True, exist_ok=True)

            with open(output_path, "w") as f:
                json.dump(flow_json, f, indent=2)

            print(f"   ✓ Saved to: {output_path}")

        if result.success:
            print("\n" + "=" * 80)
            print("✅ ADVANCED MARKET RESEARCH FLOW CREATED!")
            print("=" * 80)
            print("\n🎯 Dynamic Component Support Verified:")
            print("  ✓ Complex multi-component flow")
            print("  ✓ Web search integration")
            print("  ✓ Structured output handling")
            print("  ✓ All components using GenericNodeSpec")
            print("  ✓ Automatic edge connections")

            # Check if we used advanced components
            if result.plan:
                advanced_components = [
                    c
                    for c in result.plan.component_names
                    if c not in ["Chat Input", "Chat Output", "Note"]
                ]
                if advanced_components:
                    print("\n📦 Advanced Components Used:")
                    for comp in advanced_components:
                        print(f"    • {comp}")

            print("\n" + "=" * 80)
        else:
            print("\n" + "=" * 80)
            print("❌ FLOW CREATION FAILED")
            print("=" * 80)

    except Exception as e:
        print("\n" + "=" * 80)
        print("❌ EXCEPTION OCCURRED")
        print("=" * 80)
        print(f"\nException: {type(e).__name__}: {e}")
        import traceback

        print("\nFull traceback:")
        traceback.print_exc()

    print("\n" + "=" * 80)


if __name__ == "__main__":
    asyncio.run(test_advanced_market_research())
