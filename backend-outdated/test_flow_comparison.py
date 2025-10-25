#!/usr/bin/env python3
"""
Compare and test generated flow vs basic_prompting.json reference flow.
"""

import json


def analyze_flow(flow_path: str, name: str):
    """Analyze a Langflow flow JSON structure."""
    with open(flow_path, "r") as f:
        flow = json.load(f)

    print(f"\n{'=' * 80}")
    print(f"📊 ANALYZING: {name}")
    print(f"{'=' * 80}")

    # Get nodes and edges
    nodes = flow["data"]["nodes"]
    edges = flow["data"]["edges"]

    print(f"\n📦 Flow Name: {flow['name']}")
    print(f"📝 Description: {flow.get('description', 'N/A')}")
    print(f"🔢 Total Nodes: {len(nodes)}")
    print(f"🔗 Total Edges: {len(edges)}")

    # Analyze node types
    print("\n🏗️  NODE STRUCTURE:")
    node_types = {}
    for node in nodes:
        node_type = node["data"].get("type", "unknown")
        node_id = node["id"]
        node_display = node["data"].get("display_name", node_id)

        if node_type not in node_types:
            node_types[node_type] = []
        node_types[node_type].append({"id": node_id, "name": node_display})

    for node_type, instances in node_types.items():
        print(f"  • {node_type}: {len(instances)}")
        for inst in instances:
            print(f"    - {inst['name']} ({inst['id']})")

    # Analyze edges/connections
    print("\n🔗 CONNECTIONS:")
    for edge in edges:
        source = edge["source"]
        target = edge["target"]
        source_node = next((n for n in nodes if n["id"] == source), None)
        target_node = next((n for n in nodes if n["id"] == target), None)

        if source_node and target_node:
            source_name = source_node["data"].get("display_name", source)
            target_name = target_node["data"].get("display_name", target)
            print(f"  {source_name} → {target_name}")

    # Check for input/output components
    print("\n🎯 REQUIRED COMPONENTS:")
    has_input = any("ChatInput" in n["data"].get("type", "") for n in nodes)
    has_output = any("ChatOutput" in n["data"].get("type", "") for n in nodes)
    has_model = any(
        "Agent" in n["data"].get("type", "") or "LanguageModel" in n["data"].get("type", "")
        for n in nodes
    )

    print(f"  {'✅' if has_input else '❌'} ChatInput (for Playground)")
    print(f"  {'✅' if has_model else '❌'} Model/Agent Component")
    print(f"  {'✅' if has_output else '❌'} ChatOutput (for Playground)")

    return {
        "has_input": has_input,
        "has_output": has_output,
        "has_model": has_model,
        "nodes": len(nodes),
        "edges": len(edges),
    }


def main():
    """Main comparison function."""
    print("=" * 80)
    print("🔍 LANGFLOW FLOW COMPARISON TOOL")
    print("=" * 80)

    # Paths
    generated_flow = "generated_flows/simple_gpt-4_chatbot_20251023_153159.json"
    reference_flow = "example_flows/basic_prompting.json"

    # Analyze both flows
    print("\n📌 REFERENCE FLOW (Working Example)")
    ref_stats = analyze_flow(reference_flow, "basic_prompting.json")

    print("\n" + "=" * 80)
    print("\n📌 GENERATED FLOW (Our Creation)")
    gen_stats = analyze_flow(generated_flow, "simple_gpt-4_chatbot")

    # Compare
    print("\n" + "=" * 80)
    print("🔬 COMPARISON & ISSUES")
    print("=" * 80)

    issues = []

    if not gen_stats["has_input"]:
        issues.append("❌ Missing ChatInput component - Required for Playground interaction")

    if not gen_stats["has_output"]:
        issues.append("❌ Missing ChatOutput component - Required for Playground display")

    if gen_stats["has_input"] and gen_stats["has_output"] and gen_stats["has_model"]:
        issues.append("✅ Has all required components!")

    print("\n🐛 IDENTIFIED ISSUES:")
    for issue in issues:
        print(f"  {issue}")

    print("\n💡 RECOMMENDATIONS:")
    if not gen_stats["has_input"]:
        print("  1. Add ChatInput component at the beginning of the flow")
        print("     - This provides user input from the Playground")
        print("     - Should connect to the first processing node")

    print("\n  2. Flow pattern should be:")
    print("     ChatInput → Prompt/Model → ChatOutput")
    print("     or")
    print("     ChatInput → Prompt → Agent/Model → ChatOutput")

    print("\n  3. The reference flow uses:")
    print("     • ChatInput: Captures user message")
    print("     • Prompt: Optional system instructions")
    print("     • LanguageModel: Processes with GPT-4")
    print("     • ChatOutput: Displays response")


if __name__ == "__main__":
    main()
