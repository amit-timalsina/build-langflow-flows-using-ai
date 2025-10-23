"""FastAPI entrypoint wiring the ChatKit server and REST endpoints."""

from __future__ import annotations

from typing import Any

from chatkit.server import StreamingResult
from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.responses import Response, StreamingResponse
from pydantic import BaseModel
from starlette.responses import JSONResponse

from .chat import (
    FactAssistantServer,
    create_chatkit_server,
)
from .facts import fact_store
from .langflow.agents import create_flow_with_orchestrator

app = FastAPI(title="ChatKit API")

_chatkit_server: FactAssistantServer | None = create_chatkit_server()


def get_chatkit_server() -> FactAssistantServer:
    if _chatkit_server is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "ChatKit dependencies are missing. Install the ChatKit Python "
                "package to enable the conversational endpoint."
            ),
        )
    return _chatkit_server


@app.post("/chatkit")
async def chatkit_endpoint(
    request: Request, server: FactAssistantServer = Depends(get_chatkit_server)
) -> Response:
    payload = await request.body()
    result = await server.process(payload, {"request": request})
    if isinstance(result, StreamingResult):
        return StreamingResponse(result, media_type="text/event-stream")
    if hasattr(result, "json"):
        return Response(content=result.json, media_type="application/json")
    return JSONResponse(result)


@app.get("/facts")
async def list_facts() -> dict[str, Any]:
    facts = await fact_store.list_saved()
    return {"facts": [fact.as_dict() for fact in facts]}


@app.post("/facts/{fact_id}/save")
async def save_fact(fact_id: str) -> dict[str, Any]:
    fact = await fact_store.mark_saved(fact_id)
    if fact is None:
        raise HTTPException(status_code=404, detail="Fact not found")
    return {"fact": fact.as_dict()}


@app.post("/facts/{fact_id}/discard")
async def discard_fact(fact_id: str) -> dict[str, Any]:
    fact = await fact_store.discard(fact_id)
    if fact is None:
        raise HTTPException(status_code=404, detail="Fact not found")
    return {"fact": fact.as_dict()}


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "healthy"}


# Langflow Flow Generation Endpoint
class FlowRequest(BaseModel):
    """Request model for flow creation."""

    description: str


class FlowResponse(BaseModel):
    """Response model for flow creation."""

    success: bool
    flow_name: str | None = None
    flow_id: str | None = None
    node_count: int = 0
    edge_count: int = 0
    saved_path: str | None = None
    error_message: str | None = None


@app.post("/langflow/create-flow", response_model=FlowResponse)
async def create_langflow_flow(request: FlowRequest) -> FlowResponse:
    """
    Create a Langflow flow from a natural language description.

    This endpoint uses a multi-agent system to:
    1. Plan the flow architecture (Planner Agent)
    2. Build the Langflow JSON (Builder Agent)
    3. Post to Langflow API (Orchestrator)

    Args:
        request: Flow creation request with natural language description

    Returns:
        Flow creation result with flow ID and metadata

    Example:
        ```
        POST /langflow/create-flow
        {
            "description": "Create a chatbot with GPT-4 and memory"
        }
        ```
    """
    try:
        result = await create_flow_with_orchestrator(request.description)

        return FlowResponse(
            success=result.success,
            flow_name=result.flow_name,
            flow_id=result.flow_id,
            node_count=result.node_count,
            edge_count=result.edge_count,
            saved_path=result.saved_path,
            error_message=result.error_message,
        )
    except Exception as e:
        return FlowResponse(
            success=False,
            error_message=str(e),
        )
