#!/usr/bin/env python3
"""
CLI tool for creating Langflow flows using the multi-agent system.

Usage:
    python create_flow.py "Create a chatbot with memory"
    python create_flow.py --interactive
    python create_flow.py --file description.txt

Environment Variables:
    OPENAI_API_KEY: OpenAI API key (required)
    LANGFLOW_API_KEY: Langflow API key (required)
    LANGFLOW_BASE_URL: Langflow instance URL (default: http://127.0.0.1:7860)
"""

import argparse
import asyncio
import sys
from pathlib import Path

import nest_asyncio  # type: ignore[import-untyped]
from dotenv import load_dotenv
from langfuse import get_client
from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor

from app.langflow.agents import create_flow_with_orchestrator

load_dotenv(".env")
langfuse = get_client()
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
OpenAIAgentsInstrumentor().instrument()
nest_asyncio.apply()


async def create_flow(description: str, verbose: bool = False) -> None:
    """
    Create a Langflow flow from a natural language description.

    Args:
        description: Natural language description of the desired flow
        verbose: Enable verbose output with agent interactions
    """
    print("=" * 80)
    print("🚀 LANGFLOW FLOW GENERATOR")
    print("=" * 80)
    print(f"\n📝 Description: {description}\n")

    # Create flow with orchestrator
    result = await create_flow_with_orchestrator(description)

    print("\n" + "=" * 80)
    print("🎉 RESULT")
    print("=" * 80)

    if result.success:
        print("✅ Success!")
        print(f"📦 Flow Name: {result.flow_name}")
        print(f"🆔 Flow ID: {result.flow_id}")
        print(f"📊 Nodes: {result.node_count}")
        print(f"🔗 Edges: {result.edge_count}")
        print(f"💾 Saved to: {result.saved_path}")
    else:
        print("❌ Failed!")
        print(f"Error: {result.error_message}")
        sys.exit(1)


async def interactive_mode() -> None:
    """Run in interactive mode, prompting for flow descriptions."""
    print("=" * 80)
    print("🤖 INTERACTIVE LANGFLOW FLOW GENERATOR")
    print("=" * 80)
    print("\nEnter flow descriptions (or 'quit' to exit):\n")

    while True:
        try:
            description = input("Flow description: ").strip()
            if not description:
                continue
            if description.lower() in ("quit", "exit", "q"):
                print("\n👋 Goodbye!")
                break

            await create_flow(description)
            print("\n")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


def main():
    """Main CLI entry point."""
    # Default example flow description (used when no arguments provided)
    DEFAULT_EXAMPLE = (
        "Create a SaaS Pricing Calculator flow that calculates monthly subscription "
        "prices based on infrastructure costs, support costs, development costs, "
        "desired profit margin, and estimated number of subscribers"
    )

    parser = argparse.ArgumentParser(
        description="Create Langflow flows from natural language descriptions",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run with default example (SaaS Pricing Calculator)
  python create_flow.py
  
  # Create a simple chatbot
  python create_flow.py "Create a chatbot with GPT-4"
  
  # Create a RAG system
  python create_flow.py "Build a RAG system with Pinecone vector store"
  
  # Interactive mode
  python create_flow.py --interactive
  
  # From file
  python create_flow.py --file my_flow_description.txt
        """,
    )

    parser.add_argument(
        "description",
        nargs="?",
        help="Natural language description of the flow to create (uses default example if omitted)",
    )
    parser.add_argument("-i", "--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("-f", "--file", type=Path, help="Read flow description from a file")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    # Validate arguments
    if args.interactive:
        asyncio.run(interactive_mode())
    elif args.file:
        if not args.file.exists():
            print(f"❌ Error: File not found: {args.file}")
            sys.exit(1)
        description = args.file.read_text().strip()
        asyncio.run(create_flow(description, args.verbose))
    elif args.description:
        asyncio.run(create_flow(args.description, args.verbose))
    else:
        # Run default example if no arguments provided
        print("ℹ️  No description provided, running default example...\n")
        asyncio.run(create_flow(DEFAULT_EXAMPLE, args.verbose))


if __name__ == "__main__":
    main()
