"""Flow state management for tracking active flows in conversations."""

import json
import logging
from pathlib import Path
from typing import Dict

from .langflow.schemas import FlowSessionState, FlowSpec, Plan

logger = logging.getLogger(__name__)

# Directory for persisting flow states
FLOW_STATE_DIR = Path("data/flow_states")
FLOW_STATE_DIR.mkdir(parents=True, exist_ok=True)

# In-memory cache (loaded from disk on startup)
_flow_states: Dict[str, FlowSessionState] = {}


def _get_state_file(thread_id: str) -> Path:
    """Get the file path for a thread's flow state."""
    safe_id = thread_id.replace("/", "_").replace("\\", "_")
    return FLOW_STATE_DIR / f"{safe_id}.json"


def _load_state_from_disk(thread_id: str) -> FlowSessionState | None:
    """Load flow state from disk."""
    file_path = _get_state_file(thread_id)
    if not file_path.exists():
        return None

    try:
        with open(file_path, "r") as f:
            data = json.load(f)

        # Reconstruct FlowSessionState
        state = FlowSessionState()
        state.flow_id = data.get("flow_id")
        state.validation_attempts = data.get("validation_attempts", 0)
        state.last_error = data.get("last_error")

        # Reconstruct Plan if exists
        if data.get("plan"):
            state.plan = Plan(**data["plan"])

        # Reconstruct FlowSpec if exists
        if data.get("flow_spec"):
            state.flow_spec = FlowSpec(**data["flow_spec"])

        logger.debug(f"Loaded flow state for thread {thread_id} from disk")
        return state
    except Exception as e:
        logger.error(f"Failed to load flow state for {thread_id}: {e}")
        return None


def _save_state_to_disk(thread_id: str, state: FlowSessionState) -> None:
    """Save flow state to disk."""
    file_path = _get_state_file(thread_id)

    try:
        data = {
            "thread_id": thread_id,
            "flow_id": state.flow_id,
            "validation_attempts": state.validation_attempts,
            "last_error": state.last_error,
            "plan": state.plan.model_dump() if state.plan else None,
            "flow_spec": state.flow_spec.model_dump() if state.flow_spec else None,
        }

        # Write atomically
        temp_path = file_path.with_suffix(".tmp")
        with open(temp_path, "w") as f:
            json.dump(data, f, indent=2, default=str)
        temp_path.rename(file_path)

        logger.debug(f"Saved flow state for thread {thread_id} to disk")
    except Exception as e:
        logger.error(f"Failed to save flow state for {thread_id}: {e}")


async def get_flow_state(thread_id: str) -> FlowSessionState:
    """
    Get the current flow state for a thread.

    Args:
        thread_id: The thread ID to get state for

    Returns:
        FlowSessionState for the thread
    """
    # Check cache first
    if thread_id in _flow_states:
        return _flow_states[thread_id]

    # Try to load from disk
    state = _load_state_from_disk(thread_id)
    if state:
        _flow_states[thread_id] = state
        return state

    # Create new state
    state = FlowSessionState()
    _flow_states[thread_id] = state
    return state


async def update_flow_state(thread_id: str, state: FlowSessionState) -> None:
    """
    Update the flow state for a thread.

    Args:
        thread_id: The thread ID to update state for
        state: The new flow state
    """
    _flow_states[thread_id] = state
    _save_state_to_disk(thread_id, state)
    logger.info(f"Updated flow state for thread {thread_id}: flow_id={state.flow_id}")


async def clear_flow_state(thread_id: str) -> None:
    """
    Clear the flow state for a thread (start fresh).

    Args:
        thread_id: The thread ID to clear state for
    """
    state = FlowSessionState()
    _flow_states[thread_id] = state
    _save_state_to_disk(thread_id, state)
    logger.info(f"Cleared flow state for thread {thread_id}")


async def update_flow_spec(thread_id: str, flow_spec: FlowSpec) -> None:
    """
    Update just the FlowSpec in the thread state.

    Args:
        thread_id: The thread ID to update
        flow_spec: The new FlowSpec
    """
    state = await get_flow_state(thread_id)
    state.flow_spec = flow_spec
    await update_flow_state(thread_id, state)


async def update_plan(thread_id: str, plan: Plan) -> None:
    """
    Update just the Plan in the thread state.

    Args:
        thread_id: The thread ID to update
        plan: The new Plan
    """
    state = await get_flow_state(thread_id)
    state.plan = plan
    await update_flow_state(thread_id, state)


async def update_flow_id(thread_id: str, flow_id: str) -> None:
    """
    Update just the flow ID in the thread state.

    Args:
        thread_id: The thread ID to update
        flow_id: The Langflow flow ID
    """
    state = await get_flow_state(thread_id)
    state.flow_id = flow_id
    await update_flow_state(thread_id, state)


async def increment_validation_attempts(thread_id: str) -> None:
    """
    Increment the validation attempts counter.

    Args:
        thread_id: The thread ID to update
    """
    state = await get_flow_state(thread_id)
    state.validation_attempts += 1
    await update_flow_state(thread_id, state)


async def set_last_error(thread_id: str, error_message: str) -> None:
    """
    Set the last error message.

    Args:
        thread_id: The thread ID to update
        error_message: The error message
    """
    state = await get_flow_state(thread_id)
    state.last_error = error_message
    await update_flow_state(thread_id, state)
