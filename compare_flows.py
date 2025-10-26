#!/usr/bin/env python3
"""Side-by-side comparison of generated vs manual Market Research flows."""

import json
from pathlib import Path


def load_flows():
    """Load the latest generated flow and the manual flow."""
    # Find latest generated flow
    gen_flows = list(Path("backend").rglob("*market_research*.json"))
    gen_flows = [f for f in gen_flows if "example_flows" not in str(f)]
    gen_flows.sort(key=lambda x: x.stat().st_mtime, reverse=True)

    if not gen_flows:
        raise FileNotFoundError("No generated market research flows found")

    latest_gen = gen_flows[0]
    manual_path = Path("backend/example_flows/market_research.json")

    with open(latest_gen) as f:
        generated = json.load(f)

    with open(manual_path) as f:
        manual = json.load(f)

    print("Comparing:")
    print(f"  Generated: {latest_gen}")
    print(f"  Manual:    {manual_path}")
    print()

    return generated, manual


def compare_nodes(generated, manual):
    """Compare node types."""
    print("=" * 100)
    print("SIDE-BY-SIDE COMPARISON: Generated vs Manual Market Research Flow")
    print("=" * 100)

    print("\n### 1. NODE TYPES ###\n")
    print(f"{'Generated':<50} | {'Manual':<50}")
    print("-" * 100)

    gen_nodes = [
        (i, n["data"]["type"]) for i, n in enumerate(generated["data"]["nodes"])
    ]
    man_nodes = [(i, n["data"]["type"]) for i, n in enumerate(manual["data"]["nodes"])]

    max_len = max(len(gen_nodes), len(man_nodes))
    for i in range(max_len):
        gen_text = f"{gen_nodes[i][0]}. {gen_nodes[i][1]}" if i < len(gen_nodes) else ""
        man_text = f"{man_nodes[i][0]}. {man_nodes[i][1]}" if i < len(man_nodes) else ""

        # Normalize for comparison
        gen_normalized = gen_text.replace("ParserComponent", "parser")
        man_normalized = man_text

        match = "✓" if gen_normalized == man_normalized else "✗"
        print(f"{gen_text:<50} | {man_text:<50} {match}")


def compare_edges(generated, manual):
    """Compare edge connections."""
    print("\n### 2. EDGE CONNECTIONS ###\n")
    print(f"{'Generated':<50} | {'Manual':<50}")
    print("-" * 100)

    gen_edges = []
    for edge in generated["data"]["edges"]:
        src_type = next(
            (
                n["data"]["type"]
                for n in generated["data"]["nodes"]
                if n["id"] == edge["source"]
            ),
            "Unknown",
        )
        tgt_type = next(
            (
                n["data"]["type"]
                for n in generated["data"]["nodes"]
                if n["id"] == edge["target"]
            ),
            "Unknown",
        )
        src_handle = edge["data"]["sourceHandle"]["name"]
        tgt_handle = edge["data"]["targetHandle"]["fieldName"]
        gen_edges.append(f"{src_type}.{src_handle} → {tgt_type}.{tgt_handle}")

    man_edges = []
    for edge in manual["data"]["edges"]:
        src_type = next(
            (
                n["data"]["type"]
                for n in manual["data"]["nodes"]
                if n["id"] == edge["source"]
            ),
            "Unknown",
        )
        tgt_type = next(
            (
                n["data"]["type"]
                for n in manual["data"]["nodes"]
                if n["id"] == edge["target"]
            ),
            "Unknown",
        )
        src_handle = edge["data"]["sourceHandle"]["name"]
        tgt_handle = edge["data"]["targetHandle"]["fieldName"]
        man_edges.append(f"{src_type}.{src_handle} → {tgt_type}.{tgt_handle}")

    max_len = max(len(gen_edges), len(man_edges))
    for i in range(max_len):
        gen_text = gen_edges[i] if i < len(gen_edges) else ""
        man_text = man_edges[i] if i < len(man_edges) else ""

        # Normalize for comparison
        gen_normalized = gen_text.replace("ParserComponent", "parser").replace(
            "OpenAIModel", "LanguageModelComponent"
        )
        man_normalized = man_text

        match = "✓" if gen_normalized == man_normalized else "✗"
        print(f"{gen_text:<50} | {man_text:<50} {match}")

    return gen_edges, man_edges


def analyze_differences(generated, manual, gen_edges, man_edges):
    """Analyze key differences."""
    print("\n### 3. KEY DIFFERENCES ###\n")

    # Node type differences
    gen_types = set(n["data"]["type"] for n in generated["data"]["nodes"])
    man_types = set(n["data"]["type"] for n in manual["data"]["nodes"])

    print("Component Types:")
    only_gen = gen_types - man_types
    only_man = man_types - gen_types

    # Normalize parser
    if "ParserComponent" in only_gen and "parser" in only_man:
        only_gen.remove("ParserComponent")
        only_man.remove("parser")
        print("  ParserComponent vs parser: ⚠️  Different naming (functionally same)")

    if only_gen:
        print(f"  Only in Generated: {only_gen}")
    if only_man:
        print(f"  Only in Manual:    {only_man}")

    # Edge differences
    gen_edge_set = set(gen_edges)
    man_edge_set = set(man_edges)

    # Normalize for comparison
    gen_edge_normalized = set(
        e.replace("ParserComponent", "parser").replace(
            "OpenAIModel", "LanguageModelComponent"
        )
        for e in gen_edges
    )
    man_edge_normalized = set(man_edges)

    print(f"\nEdge Count: Generated={len(gen_edges)}, Manual={len(man_edges)}")

    if gen_edge_normalized != man_edge_normalized:
        print("\nEdge Differences (normalized):")
        only_gen = gen_edge_normalized - man_edge_normalized
        only_man = man_edge_normalized - gen_edge_normalized

        if only_gen:
            print("  Only in Generated:")
            for edge in sorted(only_gen):
                print(f"    ✗ {edge}")

        if only_man:
            print("  Only in Manual:")
            for edge in sorted(only_man):
                print(f"    ⚠️  {edge}")


def check_component_details(generated, manual):
    """Check specific component configurations."""
    print("\n### 4. COMPONENT CONFIGURATION DETAILS ###\n")

    components_to_check = [
        ("TavilySearchComponent", "TavilySearchComponent"),
        ("Agent", "Agent"),
        ("StructuredOutput", "StructuredOutput"),
        ("ParserComponent", "parser"),
        ("LanguageModelComponent", "LanguageModelComponent"),
        ("OpenAIModel", "LanguageModelComponent"),
    ]

    for gen_type, man_type in components_to_check:
        gen_node = next(
            (n for n in generated["data"]["nodes"] if n["data"]["type"] == gen_type),
            None,
        )
        man_node = next(
            (n for n in manual["data"]["nodes"] if n["data"]["type"] == man_type), None
        )

        if gen_node or man_node:
            print(f"{gen_type} vs {man_type}:")

            if gen_node and man_node:
                # Check tool_mode
                gen_tool_mode = (
                    gen_node.get("data", {}).get("node", {}).get("tool_mode")
                )
                man_tool_mode = (
                    man_node.get("data", {}).get("node", {}).get("tool_mode")
                )
                if gen_tool_mode is not None or man_tool_mode is not None:
                    match = "✓" if gen_tool_mode == man_tool_mode else "✗"
                    print(
                        f"  tool_mode: Gen={gen_tool_mode} | Man={man_tool_mode} {match}"
                    )

                # Check selected_output
                gen_output = gen_node.get("data", {}).get("selected_output")
                man_output = man_node.get("data", {}).get("selected_output")
                if gen_output or man_output:
                    match = "✓" if gen_output == man_output else "✗"
                    print(
                        f"  selected_output: Gen={gen_output} | Man={man_output} {match}"
                    )
            elif gen_node:
                print("  ⚠️  Only in Generated")
            else:
                print("  ⚠️  Only in Manual")


def main():
    """Run the comparison."""
    generated, manual = load_flows()
    compare_nodes(generated, manual)
    gen_edges, man_edges = compare_edges(generated, manual)
    analyze_differences(generated, manual, gen_edges, man_edges)
    check_component_details(generated, manual)
    print("\n" + "=" * 100)


if __name__ == "__main__":
    main()
