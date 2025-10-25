"""Flow state management for tracking active flows in conversations."""

from .langflow.schemas import FlowSessionState, FlowSpec, Plan


async def get_flow_state(thread_id: str) -> FlowSessionState:
    """
    Get the current flow state for a thread.

    Args:
        thread_id: The thread ID to get state for

    Returns:
        FlowSessionState for the thread

    Raises:
        ValueError: If thread state is not found
    """
    # TODO: Implement actual state retrieval from memory store
    # For now, return a default state
    return FlowSessionState()


async def update_flow_state(thread_id: str, state: FlowSessionState) -> None:
    """
    Update the flow state for a thread.

    Args:
        thread_id: The thread ID to update state for
        state: The new flow state
    """
    # TODO: Implement actual state storage in memory store
    pass


async def clear_flow_state(thread_id: str) -> None:
    """
    Clear the flow state for a thread (start fresh).

    Args:
        thread_id: The thread ID to clear state for
    """
    # TODO: Implement actual state clearing
    pass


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
