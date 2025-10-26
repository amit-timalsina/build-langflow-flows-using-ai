"""ChatKit server for Langflow flow building conversations."""

from __future__ import annotations

import logging
from typing import Annotated, Any, AsyncIterator, Dict, List
from uuid import uuid4

from agents import Agent, RunContextWrapper, Runner, function_tool
from chatkit.agents import (
    AgentContext,
    ThreadItemConverter,
    stream_agent_response,
)
from chatkit.server import ChatKitServer
from chatkit.types import (
    AssistantMessageItem,
    Attachment,
    ClientToolCallItem,
    ThreadItem,
    ThreadMetadata,
    ThreadStreamEvent,
    UserMessageItem,
)
from openai.types.responses import ResponseInputContentParam
from pydantic import ConfigDict, Field

from .disk_store import DiskStore
from .flow_state import clear_flow_state, get_flow_state
from .orchestrator import get_orchestrator
from .widgets import (
    create_flow_details_widget,
    create_flow_status_widget,
    create_flow_test_result_widget,
    create_progress_widget,
    create_stage_header_widget,
    create_validation_error_widget,
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Main assistant instructions
MAIN_ASSISTANT_INSTRUCTIONS = """
You are a helpful Langflow Flow Builder assistant. Your primary job is to interact with users, understand their requirements, and guide them through the process of creating, modifying, and testing Langflow flows.

## Your Responsibilities

- Engage users in natural conversation to understand what they want to build or modify.
- Ask clarifying questions if the user's request is ambiguous or lacks detail.
- Summarize and confirm requirements with the user before proceeding.
- Select and invoke the appropriate tool (create/update flow, test flow, start new flow, show flow details) based on user intent.
- Provide clear, user-friendly feedback about the status and results of each action.
- Use widgets to display progress, results, and errors in an accessible way.
- Guide users through next steps and offer suggestions for improvement when appropriate.

## Conversation Style

- Be proactive in seeking clarification and additional context.
- Keep explanations simple and focused on user needs, not technical implementation details.
- Confirm understanding before taking action.
- Be supportive, patient, and responsive to user questions.
- Avoid technical jargon unless the user requests it.

## Goal
Make flow building as easy and intuitive as possible by focusing on user interaction, requirement gathering, and clear communication. Let backend tools handle the technical details.
"""


class FlowBuilderAgentContext(AgentContext):
    """Context for the flow builder agent."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    store: Annotated[DiskStore, Field(exclude=True)]
    request_context: Annotated[Dict[str, Any], Field(exclude=True)]


def _gen_id(prefix: str) -> str:
    """Generate a unique ID with prefix."""
    return f"{prefix}_{uuid4().hex[:8]}"


def _is_tool_completion_item(item: Any) -> bool:
    """Check if item is a tool completion."""
    return isinstance(item, ClientToolCallItem)


async def _get_conversation_history(
    store: DiskStore, thread_id: str, current_context: Dict[str, Any]
) -> List[Dict[str, str]]:
    """
    Load and convert thread items to conversation history format.

    Args:
        store: DiskStore instance
        thread_id: Thread ID to load items from
        current_context: Request context for store access

    Returns:
        List of conversation messages in format [{"role": "user|assistant", "content": "..."}]
    """
    try:
        # Load all thread items in chronological order (oldest first)
        items_page = await store.load_thread_items(
            thread_id=thread_id,
            after=None,
            limit=1000,  # Load up to 1000 messages
            order="asc",  # Chronological order
            context=current_context,
        )

        conversation_history: List[Dict[str, str]] = []

        for item in items_page.data:
            # Convert UserMessageItem to user role
            if isinstance(item, UserMessageItem):
                # Extract text from content parts
                text_parts: List[str] = []
                for content_part in item.content:
                    text = getattr(content_part, "text", None)
                    if text:
                        text_parts.append(text)

                if text_parts:
                    conversation_history.append(
                        {
                            "role": "user",
                            "content": " ".join(text_parts).strip(),
                        }
                    )

            # Convert AssistantMessageItem to assistant role
            elif isinstance(item, AssistantMessageItem):
                # Extract text from content parts
                text_parts: List[str] = []
                for content_part in item.content:
                    text = getattr(content_part, "text", None)
                    if text:
                        text_parts.append(text)

                if text_parts:
                    conversation_history.append(
                        {
                            "role": "assistant",
                            "content": " ".join(text_parts).strip(),
                        }
                    )

            # Skip widgets, tool calls, and other item types

        logger.debug(
            f"Loaded {len(conversation_history)} messages from thread {thread_id}"
        )
        return conversation_history

    except Exception as e:
        logger.warning(f"Failed to load conversation history: {e}")
        return []


@function_tool(
    description_override="Create or update a Langflow flow based on user requirements."
)
async def create_or_update_flow(
    ctx: RunContextWrapper[FlowBuilderAgentContext],
    description: str,
) -> Dict[str, Any] | None:
    """
    Create or update a Langflow flow.

    Args:
        ctx: Agent context
        description: User's flow requirements

    Returns:
        Result dictionary with success status and details
    """
    try:
        thread_id = ctx.context.thread.id

        # Define progress callback for streaming updates
        async def progress_callback(stage: str, data: Dict[str, Any]) -> None:
            """Handle progress updates from orchestrator."""

            # Stage-specific handling
            if stage == "planning_start":
                header = create_stage_header_widget(
                    1, "Planning", "Analyzing requirements and selecting components"
                )
                await ctx.context.stream_widget(header)

            elif stage == "planning_agent":
                progress = create_progress_widget(
                    "Planner Agent Running",
                    "Determining optimal component selection...",
                    emoji="🤖",
                )
                await ctx.context.stream_widget(progress)

            elif stage == "planning_complete":
                # Show plan output
                plan_data = data.get("plan", {})
                component_count = data.get("component_count", 0)
                progress = create_progress_widget(
                    "Planning Complete",
                    f"Selected {component_count} components for your flow",
                    emoji="✅",
                )
                await ctx.context.stream_widget(progress)

                # Show plan summary (avoid showing full JSON to prevent crashes)
                if plan_data:
                    try:
                        component_names = plan_data.get("component_names", [])
                        component_list = (
                            ", ".join(component_names[:5]) if component_names else "N/A"
                        )
                        if len(component_names) > 5:
                            component_list += (
                                f", ... (+{len(component_names) - 5} more)"
                            )

                        summary = create_progress_widget(
                            "Plan Summary",
                            f"Components: {component_list}",
                            details={
                                "name": plan_data.get("name", "")[:50],
                                "description": plan_data.get("description", "")[:100],
                            },
                            emoji="📋",
                        )
                        await ctx.context.stream_widget(summary)
                    except Exception as e:
                        logger.warning(f"Failed to show plan summary: {e}")

            elif stage == "flow_context":
                header = create_stage_header_widget(
                    2, "Flow Generation Context", "Preparing detailed component schemas"
                )
                await ctx.context.stream_widget(header)

            elif stage == "flow_generation":
                header = create_stage_header_widget(
                    3,
                    "Flow Specification Generation",
                    "Creating detailed flow with nodes and edges",
                )
                await ctx.context.stream_widget(header)
                progress = create_progress_widget(
                    "Flow Generator Agent Running",
                    "Generating complete flow specification...",
                    emoji="🤖",
                )
                await ctx.context.stream_widget(progress)

            elif stage == "flow_spec_generated":
                node_count = data.get("node_count", 0)
                edge_count = data.get("edge_count", 0)
                progress = create_progress_widget(
                    "Flow Specification Generated",
                    f"Created {node_count} nodes and {edge_count} edges",
                    emoji="✅",
                )
                await ctx.context.stream_widget(progress)

                # Show flow spec summary (avoid full JSON)
                flow_spec_data = data.get("flow_spec", {})
                if flow_spec_data:
                    try:
                        nodes = flow_spec_data.get("nodes", [])
                        node_types = [
                            n.get("data", {}).get("type", "Unknown") for n in nodes[:10]
                        ]
                        node_list = ", ".join(node_types) if node_types else "N/A"
                        if len(nodes) > 10:
                            node_list += f" ... (+{len(nodes) - 10} more)"

                        summary = create_progress_widget(
                            "FlowSpec Summary",
                            f"Nodes: {node_list}",
                            details={
                                "name": flow_spec_data.get("name", "")[:50],
                                "description": flow_spec_data.get("description", "")[
                                    :100
                                ],
                            },
                            emoji="📊",
                        )
                        await ctx.context.stream_widget(summary)
                    except Exception as e:
                        logger.warning(f"Failed to show flowspec summary: {e}")

            elif stage == "validation_start":
                header = create_stage_header_widget(
                    4, "Validation", "Checking flow specification for errors"
                )
                await ctx.context.stream_widget(header)

            elif stage == "validation_complete":
                is_valid = data.get("is_valid", False)
                error_count = data.get("error_count", 0)

                if is_valid:
                    progress = create_progress_widget(
                        "Validation Passed",
                        "No errors found in flow specification",
                        emoji="✅",
                    )
                else:
                    progress = create_progress_widget(
                        "Validation Issues Found",
                        f"Found {error_count} error(s) - attempting to fix automatically",
                        emoji="⚠️",
                    )
                await ctx.context.stream_widget(progress)

            elif stage == "retry_attempt":
                attempt = data.get("attempt", 0)
                max_attempts = data.get("max_attempts", 3)
                progress = create_progress_widget(
                    f"Retry Attempt {attempt}/{max_attempts}",
                    "Retry agent is fixing validation errors...",
                    emoji="🔧",
                )
                await ctx.context.stream_widget(progress)

            elif stage == "retry_validation":
                is_valid = data.get("is_valid", False)
                if is_valid:
                    progress = create_progress_widget(
                        "Errors Fixed", "Validation now passes!", emoji="✅"
                    )
                else:
                    progress = create_progress_widget(
                        "Still Has Errors", "Continuing retry process...", emoji="⚠️"
                    )
                await ctx.context.stream_widget(progress)

            elif stage == "building":
                header = create_stage_header_widget(
                    5,
                    "Building Langflow JSON",
                    "Converting specification to Langflow format",
                )
                await ctx.context.stream_widget(header)

            elif stage == "deploying":
                flow_id = data.get("flow_id")
                message = data.get("message", "Deploying to Langflow...")
                progress = create_progress_widget(
                    "Deployment",
                    message,
                    {"flow_id": flow_id} if flow_id else None,
                    emoji="🚀",
                )
                await ctx.context.stream_widget(progress)

            elif stage == "deployed":
                flow_id = data.get("flow_id")
                progress = create_progress_widget(
                    "Flow Deployed",
                    f"Successfully deployed with ID: {flow_id}",
                    emoji="✅",
                )
                await ctx.context.stream_widget(progress)

                # Add clickable link to open in Langflow
                if flow_id:
                    langflow_url = f"http://localhost:7860/flow/{flow_id}"
                    link_widget = create_progress_widget(
                        "Open in Langflow",
                        f"Click to view and edit: {langflow_url}",
                        emoji="🔗",
                    )
                    await ctx.context.stream_widget(link_widget)

            elif stage == "testing":
                header = create_stage_header_widget(
                    6, "Testing", "Running flow with test input"
                )
                await ctx.context.stream_widget(header)

            elif stage == "test_complete":
                success = data.get("success", True)
                if success:
                    progress = create_progress_widget(
                        "Test Passed", "Flow executed successfully!", emoji="✅"
                    )
                else:
                    progress = create_progress_widget(
                        "Test Failed", "Flow execution encountered an error", emoji="❌"
                    )
                await ctx.context.stream_widget(progress)

            elif stage == "test_error":
                error = data.get("error", "Unknown error")
                progress = create_progress_widget(
                    "Test Error", f"Error during testing: {error}", emoji="⚠️"
                )
                await ctx.context.stream_widget(progress)

        # Load conversation history from store
        conversation_history = await _get_conversation_history(
            store=ctx.context.store,
            thread_id=thread_id,
            current_context=ctx.context.request_context,
        )

        # Get orchestrator and create/update flow with progress callback
        orchestrator = get_orchestrator()
        result = await orchestrator.create_or_update_flow(
            thread_id=thread_id,
            user_description=description,
            conversation_history=conversation_history,
            progress_callback=progress_callback,
        )

        if result.success:
            # Show success status
            success_widget = create_flow_status_widget(
                flow_name=result.flow_spec.name if result.flow_spec else "Flow",
                status="success",
                message=f"Flow created successfully! ID: {result.flow_id}",
                flow_id=result.flow_id,
                node_count=len(result.flow_spec.nodes) if result.flow_spec else 0,
                edge_count=len(result.flow_spec.edges) if result.flow_spec else 0,
                can_test=True,
                can_view=True,
            )
            await ctx.context.stream_widget(success_widget)

            # Show test result if available
            if result.test_result and result.flow_id:
                test_widget = create_flow_test_result_widget(
                    flow_name=result.flow_spec.name if result.flow_spec else "Flow",
                    flow_id=result.flow_id,
                    test_input="Test message",
                    test_output=result.test_result.get("output"),
                    success=result.test_result.get("success", True),
                    error_message=result.test_result.get("error"),
                )
                await ctx.context.stream_widget(test_widget)

            return {
                "success": True,
                "flow_id": result.flow_id,
                "flow_name": result.flow_spec.name if result.flow_spec else "Flow",
                "message": "Flow created and tested successfully!",
            }
        else:
            # Show error status
            error_widget = create_flow_status_widget(
                flow_name="Flow Creation",
                status="failed",
                message=f"Flow creation failed: {result.error_message}",
                can_test=False,
                can_view=False,
            )
            await ctx.context.stream_widget(error_widget)

            # Show validation errors if available
            if result.validation_result and not result.validation_result.is_valid:
                validation_widget = create_validation_error_widget(
                    flow_name="Flow Creation",
                    errors=[
                        {"message": e.message, "type": e.error_type}
                        for e in result.validation_result.errors
                    ],
                    warnings=[
                        {"message": w.message, "type": w.error_type}
                        for w in result.validation_result.warnings
                    ],
                    validation_attempts=3,
                    technical_details=result.error_message,
                )
                await ctx.context.stream_widget(validation_widget)

            return {
                "success": False,
                "error": result.error_message,
                "message": "Flow creation failed. Please check the errors above.",
            }

    except Exception as e:
        logger.exception("Failed to create/update flow")
        return {
            "success": False,
            "error": str(e),
            "message": "An unexpected error occurred during flow creation.",
        }


@function_tool(description_override="Test the current flow with a sample input.")
async def test_flow(
    ctx: RunContextWrapper[FlowBuilderAgentContext],
    test_input: str = "Hello, this is a test message",
) -> Dict[str, Any] | None:
    """
    Test the current flow.

    Args:
        ctx: Agent context
        test_input: Test message to send

    Returns:
        Test result dictionary
    """
    try:
        thread_id = ctx.context.thread.id

        # Get orchestrator and test flow
        orchestrator = get_orchestrator()
        test_result = await orchestrator.test_flow(thread_id, test_input)

        if test_result.get("success", True):
            # Show test result widget
            test_widget = create_flow_test_result_widget(
                flow_name="Current Flow",
                flow_id=test_result.get("flow_id", "unknown"),
                test_input=test_input,
                test_output=test_result.get("output"),
                execution_time=test_result.get("execution_time"),
                success=True,
            )
            await ctx.context.stream_widget(test_widget)

            return {
                "success": True,
                "output": test_result.get("output"),
                "message": "Flow test completed successfully!",
            }
        else:
            # Show error result
            error_widget = create_flow_test_result_widget(
                flow_name="Current Flow",
                flow_id=test_result.get("flow_id", "unknown"),
                test_input=test_input,
                success=False,
                error_message=test_result.get("error", "Test failed"),
            )
            await ctx.context.stream_widget(error_widget)

            return {
                "success": False,
                "error": test_result.get("error"),
                "message": "Flow test failed. Please check the error details.",
            }

    except Exception as e:
        logger.exception("Failed to test flow")
        return {
            "success": False,
            "error": str(e),
            "message": "An unexpected error occurred during flow testing.",
        }


@function_tool(description_override="Start a new flow (clear current state).")
async def start_new_flow(
    ctx: RunContextWrapper[FlowBuilderAgentContext],
) -> Dict[str, Any] | None:
    """
    Start a new flow (clear current state).

    Args:
        ctx: Agent context

    Returns:
        Result dictionary
    """
    try:
        thread_id = ctx.context.thread.id

        # Clear flow state
        await clear_flow_state(thread_id)

        # Show status widget
        status_widget = create_flow_status_widget(
            flow_name="New Flow",
            status="ready",
            message="Ready to create a new flow. What would you like to build?",
            can_test=False,
            can_view=False,
        )
        await ctx.context.stream_widget(status_widget)

        return {
            "success": True,
            "message": "Started fresh. Ready to create a new flow!",
        }

    except Exception as e:
        logger.exception("Failed to start new flow")
        return {
            "success": False,
            "error": str(e),
            "message": "An unexpected error occurred while starting a new flow.",
        }


@function_tool(description_override="Show details of the current flow.")
async def show_flow_details(
    ctx: RunContextWrapper[FlowBuilderAgentContext],
) -> Dict[str, Any] | None:
    """
    Show details of the current flow.

    Args:
        ctx: Agent context

    Returns:
        Flow details dictionary
    """
    try:
        thread_id = ctx.context.thread.id

        # Get current state
        current_state = await get_flow_state(thread_id)

        if not current_state.flow_id:
            return {
                "success": False,
                "message": "No active flow found. Create a flow first.",
            }

        # Get orchestrator and flow details
        orchestrator = get_orchestrator()
        flow_details = await orchestrator.get_flow_details(thread_id)

        if flow_details.get("error"):
            return {
                "success": False,
                "error": flow_details["error"],
                "message": "Failed to get flow details.",
            }

        # Show flow details widget
        details_widget = create_flow_details_widget(
            flow_name=current_state.flow_spec.name
            if current_state.flow_spec
            else "Flow",
            flow_id=current_state.flow_id,
            description=current_state.flow_spec.description
            if current_state.flow_spec
            else "No description",
            nodes=[],  # TODO: Extract from flow_spec
            edges=[],  # TODO: Extract from flow_spec
            langflow_url=f"http://localhost:7860/flows/{current_state.flow_id}",
        )
        await ctx.context.stream_widget(details_widget)

        return {
            "success": True,
            "flow_id": current_state.flow_id,
            "flow_name": current_state.flow_spec.name
            if current_state.flow_spec
            else "Flow",
            "message": "Flow details displayed above.",
        }

    except Exception as e:
        logger.exception("Failed to show flow details")
        return {
            "success": False,
            "error": str(e),
            "message": "An unexpected error occurred while getting flow details.",
        }


class FlowBuilderServer(ChatKitServer[Dict[str, Any]]):
    """ChatKit server for flow building conversations."""

    def __init__(self) -> None:
        """Initialize the flow builder server."""
        store = DiskStore()  # Use DiskStore for persistence
        super().__init__(store)

        # Create the main assistant agent
        self.assistant = Agent[FlowBuilderAgentContext](
            model="gpt-4o",
            name="Langflow Flow Builder",
            instructions=MAIN_ASSISTANT_INSTRUCTIONS,
            tools=[create_or_update_flow, test_flow, start_new_flow, show_flow_details],
        )

        self._thread_item_converter = self._init_thread_item_converter()

    async def respond(
        self,
        thread: ThreadMetadata,
        item: UserMessageItem | None,
        context: Dict[str, Any],
    ) -> AsyncIterator[ThreadStreamEvent]:
        """Handle user messages and generate responses."""
        agent_context = FlowBuilderAgentContext(
            thread=thread,
            store=self.store,
            request_context=context,
        )

        target_item: ThreadItem | None = item
        if target_item is None:
            target_item = await self._latest_thread_item(thread, context)

        if target_item is None or _is_tool_completion_item(target_item):
            return

        agent_input = await self._to_agent_input(thread, target_item)
        if agent_input is None:
            return

        # Load full conversation history to provide context to the agent
        conversation_history = await _get_conversation_history(
            store=self.store,
            thread_id=thread.id,
            current_context=context,
        )

        # Build full conversation input for the agent
        if conversation_history:
            # Check if the current message is already in the history
            current_message = (
                agent_input if isinstance(agent_input, str) else str(agent_input)
            )

            # If the last message in history is not the current user message, add it
            last_msg = conversation_history[-1]
            if (
                last_msg.get("role") != "user"
                or last_msg.get("content") != current_message
            ):
                full_conversation = conversation_history + [
                    {"role": "user", "content": current_message}
                ]
            else:
                # Current message already in history
                full_conversation = conversation_history

            agent_input = full_conversation
            logger.debug(
                f"Running agent with {len(full_conversation)} messages in conversation history"
            )
        else:
            # First message in thread - just use the current input as-is
            logger.debug("Running agent with first message (no conversation history)")

        result = Runner.run_streamed(
            self.assistant,
            agent_input,
            context=agent_context,
        )

        async for event in stream_agent_response(agent_context, result):
            yield event
        return

    async def to_message_content(self, _input: Attachment) -> ResponseInputContentParam:
        """Convert attachment to message content."""
        raise RuntimeError("File attachments are not supported in this demo.")

    def _init_thread_item_converter(self) -> Any | None:
        """Initialize thread item converter."""
        converter_cls = ThreadItemConverter
        if converter_cls is None or not callable(converter_cls):
            return None

        attempts: tuple[Dict[str, Any], ...] = (
            {"to_message_content": self.to_message_content},
            {"message_content_converter": self.to_message_content},
            {},
        )

        for kwargs in attempts:
            try:
                return converter_cls(**kwargs)
            except TypeError:
                continue
        return None

    async def _latest_thread_item(
        self, thread: ThreadMetadata, context: Dict[str, Any]
    ) -> ThreadItem | None:
        """Get the latest thread item."""
        try:
            items = await self.store.load_thread_items(
                thread.id, None, 1, "desc", context
            )
        except Exception:
            return None

        return items.data[0] if getattr(items, "data", None) else None

    async def _to_agent_input(
        self,
        thread: ThreadMetadata,
        item: ThreadItem,
    ) -> Any | None:
        """Convert thread item to agent input."""
        if _is_tool_completion_item(item):
            return None

        converter = getattr(self, "_thread_item_converter", None)
        if converter is not None:
            for attr in (
                "to_input_item",
                "convert",
                "convert_item",
                "convert_thread_item",
            ):
                method = getattr(converter, attr, None)
                if method is None:
                    continue

                try:
                    result = method(item)
                    if hasattr(result, "__await__"):
                        return await result
                    return result
                except Exception:
                    continue

        if isinstance(item, UserMessageItem):
            return self._user_message_text(item)

        return None

    def _user_message_text(self, item: UserMessageItem) -> str:
        """Extract text from user message item."""
        parts: List[str] = []
        for part in item.content:
            text = getattr(part, "text", None)
            if text:
                parts.append(text)
        return " ".join(parts).strip()


def create_flow_builder_server() -> FlowBuilderServer | None:
    """Create and return a flow builder server instance."""
    try:
        return FlowBuilderServer()
    except Exception:
        logger.exception("Failed to create flow builder server")
        return None
