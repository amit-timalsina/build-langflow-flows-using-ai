"""
In this module, we have following objectives:

1. Define OpenAI agents python
2. Define tools for the agent
3. Use LLM to generate complete Langflow flows from user descriptions
4. The created flow will be sent to Langflow server using its API

"""

import json
from datetime import datetime
from pathlib import Path

import httpx
import nest_asyncio  # type: ignore[import-untyped]
from agents import Agent, Runner, function_tool
from dotenv import load_dotenv
from langfuse import get_client
from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor

from app.langflow import build_flow_from_spec, plan_flow

load_dotenv(".env")
langfuse = get_client()

# Verify connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
OpenAIAgentsInstrumentor().instrument()
nest_asyncio.apply()

langflow_base_api_url = "http://localhost:7860"


@function_tool
async def create_langflow_flow(flow_description: str):
    """
    Create a complete Langflow flow based on a description.

    This tool uses AI to automatically design and create a flow with all necessary
    components including prompts, agents, tools, and connections.

    Available node types:
    - Prompt nodes with custom variables
    - AI Agent nodes with system instructions
    - Calculator tool for arithmetic operations
    - Note nodes for documentation
    - ChatOutput for displaying results

    The AI will determine:
    - What nodes are needed
    - How to configure each node
    - How to connect them together
    - What prompts and instructions to use

    Args:
        flow_description: Description of what the flow should do.
            Examples:
            - "A SaaS pricing calculator that computes subscription prices based on costs and profit margin"
            - "A customer support bot that answers questions about products"
            - "A data analysis flow that processes CSV data and generates insights"

    Returns:
        Success message with flow details
    """
    print(f"\n🤖 Planning flow for: {flow_description}")

    # Step 1: Use LLM to plan the complete flow
    flow_spec = await plan_flow(flow_description)

    print("\n📋 Flow Plan Generated:")
    print(f"   Name: {flow_spec.name}")
    print(f"   Description: {flow_spec.description}")
    print(f"   Nodes: {len(flow_spec.nodes)}")
    print(f"   Edges: {len(flow_spec.edges)}")
    print(f"   Tags: {', '.join(flow_spec.tags)}")

    # Print node details
    print("\n📦 Nodes:")
    for i, node in enumerate(flow_spec.nodes):
        print(f"   {i}. {node.node_type}")

    # Print edge details
    print("\n🔗 Connections:")
    for edge in flow_spec.edges:
        print(f"   {edge.source_node_index} -> {edge.target_node_index} ({edge.connection_type})")

    # Step 2: Build the actual flow from the spec
    print("\n🏗️  Building flow from specification...")
    created_flow = build_flow_from_spec(flow_spec)

    print("✅ Flow built successfully!")
    print(f"   Total nodes: {len(created_flow['data']['nodes'])}")
    print(f"   Total edges: {len(created_flow['data']['edges'])}")

    # Save the generated flow to file for inspection
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    flow_filename = f"{flow_spec.name.replace(' ', '_').lower()}_{timestamp}.json"
    output_dir = Path("generated_flows")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / flow_filename

    with open(output_path, "w") as f:
        json.dump(created_flow, f, indent=2)

    print(f"\n💾 Saved flow to: {output_path}")

    # Step 3: Post to Langflow API
    print("\n📤 Posting to Langflow API...")
    headers = {"x-api-key": "sk-lmZaiURgA6dQFlimhJhAsnG5CMTRaFTqAzIKt7rnpJk"}
    response = httpx.post(
        f"{langflow_base_api_url}/api/v1/flows/",
        json=created_flow,
        headers=headers,
        timeout=30.0,
    )

    if response.status_code == 200 or response.status_code == 201:
        flow_data = response.json()
        flow_id = flow_data.get("id", "unknown")
        print("✅ Successfully created in Langflow!")
        print(f"   Flow ID: {flow_id}")
        return (
            f"Successfully created flow '{flow_spec.name}' with "
            f"{len(created_flow['data']['nodes'])} nodes and "
            f"{len(created_flow['data']['edges'])} connections. "
            f"Flow ID: {flow_id}"
        )
    else:
        error_msg = f"Failed to create flow. Status: {response.status_code}"
        print(f"❌ {error_msg}")
        print(f"   Response: {response.text}")
        return error_msg


agent = Agent(
    name="FlowCreatorAgent",
    model="gpt-4o-mini",
    tools=[create_langflow_flow],
)


async def main():
    prompt = (
        "Create a SaaS Pricing Calculator flow that calculates monthly subscription "
        "prices based on infrastructure costs, support costs, development costs, "
        "desired profit margin, and estimated number of subscribers"
    )
    response = await Runner.run(
        starting_agent=agent,
        input=prompt,
        max_turns=5,
    )
    print("\n" + "=" * 50)
    print("🎉 FINAL AGENT RESPONSE")
    print("=" * 50)
    print(response)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
