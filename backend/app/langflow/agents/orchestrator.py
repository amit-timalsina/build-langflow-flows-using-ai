"""
Deterministic Orchestrator - Coordinates multi-agent flow generation.

This is NOT an LLM agent - it's a deterministic function that orchestrates:
1. Planner Agent (LLM) - Designs the flow architecture
2. Builder (deterministic) - Converts FlowSpec to Langflow JSON
3. API posting with retry logic and exponential backoff

Simple linear workflow: Plan → Build → Save → Post → Return Result
"""

import asyncio
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any

import httpx
from pydantic import BaseModel

from app.langflow import build_flow_from_spec
from app.langflow.agents.planner import get_component_registry, plan_flow_with_agent


class FlowCreationResult(BaseModel):
    """Final result of flow creation process."""

    success: bool
    flow_name: str
    flow_id: str | None = None
    node_count: int = 0
    edge_count: int = 0
    saved_path: str | None = None
    error_message: str | None = None


async def post_to_langflow_api(
    flow_json: dict[str, Any],
    langflow_api_url: str = "http://localhost:7860",
    langflow_api_key: str | None = None,
    max_retries: int = 3,
) -> dict[str, Any]:
    """
    Post a Langflow flow to the API with retry logic and exponential backoff.

    Args:
        flow_json: Complete Langflow flow JSON
        langflow_api_url: Base URL of Langflow API
        langflow_api_key: API key for authentication (if None, reads from LANGFLOW_API_KEY env var)
        max_retries: Maximum number of retry attempts

    Returns:
        API response with flow_id if successful

    Raises:
        Exception: If all retries fail
    """
    # Read from environment variable if not provided
    api_key = langflow_api_key or os.getenv("LANGFLOW_API_KEY", "")
    headers = {"x-api-key": api_key}
    url = f"{langflow_api_url}/api/v1/flows/"

    for attempt in range(max_retries):
        try:
            print(
                f"\n📤 Posting to Langflow API (attempt {attempt + 1}/{max_retries})..."
            )

            response = httpx.post(url, json=flow_json, headers=headers, timeout=30.0)

            if response.status_code in [200, 201]:
                flow_data = response.json()
                flow_id = flow_data.get("id", "unknown")
                print(f"✅ Successfully created in Langflow! Flow ID: {flow_id}")
                return {"success": True, "flow_id": flow_id, "response": flow_data}

            else:
                print(f"❌ API returned status {response.status_code}: {response.text}")
                if attempt < max_retries - 1:
                    wait_time = 2**attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"⏳ Waiting {wait_time}s before retry...")
                    await asyncio.sleep(wait_time)

        except Exception as e:
            print(f"❌ API request failed: {str(e)}")
            if attempt < max_retries - 1:
                wait_time = 2**attempt
                print(f"⏳ Waiting {wait_time}s before retry...")
                await asyncio.sleep(wait_time)
            else:
                raise

    raise Exception(f"Failed to create flow after {max_retries} attempts")


def save_flow_to_file(flow_json: dict[str, Any], flow_name: str) -> str:
    """
    Save generated flow JSON to file for inspection.

    Args:
        flow_json: Complete Langflow flow JSON
        flow_name: Name of the flow for filename

    Returns:
        Path where the flow was saved
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    flow_filename = f"{flow_name.replace(' ', '_').lower()}_{timestamp}.json"
    output_dir = Path("generated_flows")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / flow_filename

    with open(output_path, "w") as f:
        json.dump(flow_json, f, indent=2)

    print(f"\n💾 Saved flow to: {output_path}")
    return str(output_path)


async def create_flow_with_orchestrator(
    flow_description: str, run_hooks: Any | None = None
) -> FlowCreationResult:
    """
    Deterministic orchestration of flow creation workflow.

    This is a simple function that coordinates the agents in a linear workflow:
    1. Call Planner agent to generate FlowSpec
    2. Call deterministic builder to convert FlowSpec to Langflow JSON
    3. Save flow JSON to file
    4. Post to Langflow API with retry logic
    5. Return FlowCreationResult

    Args:
        flow_description: Natural language description of desired flow
        run_hooks: Optional RunHooks instance for observability (passed to planner)

    Returns:
        FlowCreationResult with success status and details

    Example:
        >>> from app.langflow.agents.hooks import create_run_hooks
        >>> hooks = create_run_hooks()
        >>> result = await create_flow_with_orchestrator(
        ...     "Create a SaaS pricing calculator flow",
        ...     run_hooks=hooks
        ... )
        >>> print(f"Success: {result.success}, Flow ID: {result.flow_id}")
    """
    print(f"\n🤖 Starting flow creation for: {flow_description}")

    try:
        # Step 0: Initialize component registry
        print("\n🔄 Step 0: Initializing component registry...")
        registry = await get_component_registry()
        print(f"✅ Registry initialized with {len(registry.components)} components")

        # Step 1: Plan with Planner Agent (LLM)
        print("\n📋 Step 1: Planning flow with Planner Agent...")
        flow_spec = await plan_flow_with_agent(flow_description)

        print(f"✅ Flow plan generated: {flow_spec.name}")
        print(f"   Nodes: {len(flow_spec.nodes)}, Edges: {len(flow_spec.edges)}")

        # Step 2: Build with deterministic builder (no LLM)
        print("\n🏗️  Step 2: Building Langflow JSON...")
        flow_json = build_flow_from_spec(flow_spec, registry)

        print("✅ Flow built successfully!")
        print(f"   Total nodes: {len(flow_json['data']['nodes'])}")
        print(f"   Total edges: {len(flow_json['data']['edges'])}")

        # Step 3: Save to file
        print("\n💾 Step 3: Saving flow to file...")
        saved_path = save_flow_to_file(flow_json, flow_spec.name)

        # Step 4: Post to Langflow API with retries
        print("\n📤 Step 4: Posting to Langflow API...")
        api_result = await post_to_langflow_api(flow_json)

        # Step 5: Return success result
        return FlowCreationResult(
            success=True,
            flow_name=flow_spec.name,
            flow_id=api_result["flow_id"],
            node_count=len(flow_json["data"]["nodes"]),
            edge_count=len(flow_json["data"]["edges"]),
            saved_path=saved_path,
        )

    except Exception as e:
        print(f"\n❌ Flow creation failed: {str(e)}")
        import traceback

        traceback.print_exc()

        return FlowCreationResult(
            success=False,
            flow_name=flow_description[:50],
            error_message=str(e),
        )
