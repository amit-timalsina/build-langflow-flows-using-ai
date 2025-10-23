"""
Multi-Agent Langflow Flow Generator using OpenAI Agents SDK.

This module demonstrates the multi-agent orchestration pattern with:
- Orchestrator Agent: Routes and coordinates the workflow
- Planner Agent: Designs flow architecture from natural language
- Builder Agent: Converts FlowSpec to Langflow JSON

Architecture:
User → Orchestrator → Planner → Orchestrator → Builder → Orchestrator → Langflow API

Based on OpenAI Agents SDK patterns:
- Agent handoffs for task delegation
- RunContextWrapper for shared state
- AgentHooks for observability
- Retry mechanisms with exponential backoff
"""

import asyncio

import nest_asyncio  # type: ignore[import-untyped]
from dotenv import load_dotenv
from langfuse import get_client
from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor

from app.langflow.agents import create_flow_with_orchestrator

load_dotenv(".env")
langfuse = get_client()

# Verify connection
if langfuse.auth_check():
    print("✅ Langfuse client is authenticated and ready!")
else:
    print("❌ Authentication failed. Please check your credentials and host.")

OpenAIAgentsInstrumentor().instrument()
nest_asyncio.apply()


async def main():
    """
    Main entry point demonstrating multi-agent flow generation.

    The orchestrator coordinates:
    1. Planner agent generates FlowSpec from description
    2. Builder agent converts FlowSpec to Langflow JSON
    3. API posting with retry logic (3 attempts, exponential backoff)
    """
    from app.langflow.agents.hooks import create_run_hooks

    flow_description = (
        "Create a SaaS Pricing Calculator flow that calculates monthly subscription "
        "prices based on infrastructure costs, support costs, development costs, "
        "desired profit margin, and estimated number of subscribers"
    )

    print("=" * 80)
    print("🚀 MULTI-AGENT LANGFLOW FLOW GENERATOR")
    print("=" * 80)

    # Create run hooks for observability
    run_hooks = create_run_hooks(enable_langfuse=True)

    result = await create_flow_with_orchestrator(flow_description, run_hooks=run_hooks)

    print("\n" + "=" * 80)
    print("🎉 FLOW CREATION RESULT")
    print("=" * 80)
    print(f"Success: {result.success}")
    print(f"Flow Name: {result.flow_name}")
    print(f"Flow ID: {result.flow_id}")
    print(f"Nodes: {result.node_count}")
    print(f"Edges: {result.edge_count}")
    print(f"Saved Path: {result.saved_path}")

    if result.error_message:
        print(f"❌ Error: {result.error_message}")


if __name__ == "__main__":
    asyncio.run(main())
