"""FastAPI entrypoint for Langflow Flow Builder ChatKit application."""

from __future__ import annotations

from typing import Any

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, StreamingResponse
from starlette.responses import JSONResponse
from chatkit.server import StreamingResult

from langfuse import get_client
from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor


from .chat import FlowBuilderServer, create_flow_builder_server
from .flow_state import get_flow_state

load_dotenv(".env")
app = FastAPI(title="Langflow Flow Builder API")
langfuse = get_client()
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
OpenAIAgentsInstrumentor().instrument()


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5170",
        "http://127.0.0.1:5170",
        "http://localhost:5173",  # Alternative Vite port
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_flow_builder_server: FlowBuilderServer | None = create_flow_builder_server()


def get_flow_builder_server() -> FlowBuilderServer:
    """Get the flow builder server instance."""
    if _flow_builder_server is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "ChatKit dependencies are missing. Install the ChatKit Python "
                "package to enable the conversational endpoint."
            ),
        )
    return _flow_builder_server


@app.post("/chatkit")
async def chatkit_endpoint(
    request: Request, server: FlowBuilderServer = Depends(get_flow_builder_server)
) -> Response:
    """Main ChatKit endpoint for flow building conversations."""
    payload = await request.body()
    result = await server.process(payload, {"request": request})
    if isinstance(result, StreamingResult):
        return StreamingResponse(result, media_type="text/event-stream")
    if hasattr(result, "json"):
        return Response(content=result.json, media_type="application/json")
    return JSONResponse(result)


@app.get("/flow-state/{thread_id}")
async def get_flow_state_endpoint(thread_id: str) -> dict[str, Any]:
    """Get current flow state for a thread."""
    import logging

    logger = logging.getLogger(__name__)

    try:
        logger.info(f"Getting flow state for thread: {thread_id}")
        state = await get_flow_state(thread_id)

        result = {
            "thread_id": thread_id,
            "flow_id": state.flow_id,
            "flow_name": state.flow_spec.name if state.flow_spec else None,
            "status": "active" if state.flow_id else "none",
            "node_count": len(state.flow_spec.nodes) if state.flow_spec else 0,
            "edge_count": len(state.flow_spec.edges) if state.flow_spec else 0,
            "validation_attempts": state.validation_attempts,
        }

        logger.info(f"Flow state result: {result}")
        return result
    except Exception as e:
        logger.error(f"Error getting flow state: {e}", exc_info=True)
        raise HTTPException(status_code=404, detail=f"Flow state not found: {str(e)}")


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy", "service": "langflow-flow-builder"}
