"""Main orchestrator for the Langflow flow generation pipeline."""

import logging
from typing import Any, Awaitable, Callable, Dict, List, Optional

from agents import Runner


from .agents import create_planning_context, create_retry_context
from .agents.flow_agent_context import get_flow_agent_user_input_context
from .agents.flow_agent import create_flow_agent
from .agents.planner_agent import create_planner_agent
from .agents.retry_agent import create_retry_agent
from .flow_state import (
    get_flow_state,
    increment_validation_attempts,
    set_last_error,
    update_flow_id,
    update_flow_spec,
    update_plan,
)
from .langflow import build_flow_from_spec
from .langflow.node_library import ComponentRegistry
from .langflow.node_library.catalog import generate_full_catalog_for_planner
from .langflow.schemas import FlowSpec, Plan, ValidationResult
from .langflow_api import (
    create_flow_with_retry,
    get_langflow_client,
    update_flow_with_retry,
)
from .validator import validate_flow_spec

logger = logging.getLogger(__name__)


class FlowGenerationResult:
    """Result of flow generation process."""

    def __init__(
        self,
        success: bool,
        flow_id: Optional[str] = None,
        flow_spec: Optional[FlowSpec] = None,
        plan: Optional[Plan] = None,
        validation_result: Optional[ValidationResult] = None,
        error_message: Optional[str] = None,
        test_result: Optional[Dict[str, Any]] = None,
    ):
        self.success = success
        self.flow_id = flow_id
        self.flow_spec = flow_spec
        self.plan = plan
        self.validation_result = validation_result
        self.error_message = error_message
        self.test_result = test_result


class FlowOrchestrator:
    """Orchestrates the complete flow generation pipeline."""

    def __init__(self) -> None:
        """Initialize the orchestrator."""
        self.component_registry: Optional[ComponentRegistry] = None
        self.component_catalog: str = ""
        self.component_schemas: Dict[str, Any] = {}

    async def _save_flow_to_disk(
        self, flow_spec: FlowSpec, flow_json: Dict[str, Any]
    ) -> None:
        """Save generated flow to disk for debugging and comparison."""
        import json
        from datetime import datetime
        from pathlib import Path

        # Create output directory
        output_dir = Path("generated_flows")
        output_dir.mkdir(parents=True, exist_ok=True)

        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Sanitize flow name for filename
        safe_name = "".join(
            c if c.isalnum() or c in (" ", "_") else "_" for c in flow_spec.name
        )
        safe_name = safe_name.replace(" ", "_").lower()
        filename = f"{safe_name}_{timestamp}.json"

        output_path = output_dir / filename

        # Save flow JSON
        with open(output_path, "w") as f:
            json.dump(flow_json, f, indent=2)

        logger.info(f"Saved generated flow to: {output_path}")

    async def initialize(self) -> None:
        """Initialize the orchestrator with component registry."""
        if self.component_registry is None:
            self.component_registry = ComponentRegistry()
            await self.component_registry.initialize(
                langflow_url="http://localhost:7860",
                use_cache=True,
                force_refresh=False,
            )

            # Generate FULL catalog for Planner (name + description only)
            self.component_catalog = generate_full_catalog_for_planner(
                self.component_registry
            )

            # Build ALL component schemas (for Flow Generator to use after planning)
            self.component_schemas = {
                name: {
                    "description": comp.description,
                    "inputs": [
                        {
                            "name": inp.name,
                            "display_name": inp.display_name,
                            "type": inp.type,
                            "required": inp.required,
                            "options": inp.options,
                            "default": inp.default,
                        }
                        for inp in comp.inputs
                    ],
                    "outputs": [
                        {
                            "name": out.name,
                            "display_name": out.display_name,
                            "type": out.type,
                        }
                        for out in comp.outputs
                    ],
                }
                for name, comp in self.component_registry.components.items()
            }

    async def create_or_update_flow(
        self,
        thread_id: str,
        user_description: str,
        conversation_history: List[Dict[str, Any]],
        progress_callback: Optional[Callable[[str, Any], Awaitable[None]]] = None,
    ) -> FlowGenerationResult:
        """
        Create or update a flow based on user description.

        Args:
            thread_id: Thread ID for state tracking
            user_description: User's flow requirements
            conversation_history: Conversation context
            progress_callback: Optional callback for progress updates (stage_name, data)

        Returns:
            FlowGenerationResult with success status and details
        """
        try:
            # Initialize if needed
            await self.initialize()

            # Get current state
            current_state = await get_flow_state(thread_id)

            # Add user description to conversation history if not already present
            if user_description and (
                not conversation_history
                or conversation_history[-1].get("content") != user_description
            ):
                conversation_history = conversation_history + [
                    {"role": "user", "content": user_description}
                ]

            # Step 1: Planning Context Creator
            if progress_callback:
                await progress_callback(
                    "planning_start", {"message": "Creating planning context..."}
                )

            system_instructions, input_context = create_planning_context(
                conversation_history, current_state, self.component_catalog
            )

            # Step 2: Planner Agent
            if progress_callback:
                await progress_callback(
                    "planning_agent", {"message": "Running planner agent..."}
                )

            planner = create_planner_agent(system_instructions)
            plan_result = await Runner.run(
                starting_agent=planner, input=input_context, max_turns=1
            )
            plan = plan_result.final_output

            if not isinstance(plan, Plan):
                return FlowGenerationResult(
                    success=False,
                    error_message="Planner agent failed to generate valid Plan",
                )

            # Update state with plan
            await update_plan(thread_id, plan)

            if progress_callback:
                await progress_callback(
                    "planning_complete",
                    {
                        "plan": plan.model_dump(),
                        "component_count": len(plan.component_names),
                    },
                )

            # Step 3: Flow Context Creator
            if progress_callback:
                await progress_callback(
                    "flow_context", {"message": "Preparing flow generation context..."}
                )

            # Get detailed schemas for ONLY the components in the plan
            selected_schemas = {
                name: self.component_schemas[name]
                for name in plan.component_names
                if name in self.component_schemas
            }

            flow_context = get_flow_agent_user_input_context(
                conversation_history,
                current_state,
                plan,
            )

            # Step 4: Flow Generator Agent
            if progress_callback:
                await progress_callback(
                    "flow_generation",
                    {"message": "Generating detailed flow specification..."},
                )

            flow_agent = create_flow_agent(selected_schemas)
            flow_result = await Runner.run(
                starting_agent=flow_agent, input=flow_context, max_turns=1
            )
            flow_spec = flow_result.final_output

            if not isinstance(flow_spec, FlowSpec):
                return FlowGenerationResult(
                    success=False,
                    error_message="Flow generator agent failed to generate valid FlowSpec",
                )

            if progress_callback:
                await progress_callback(
                    "flow_spec_generated",
                    {
                        "flow_spec": flow_spec.model_dump(),
                        "node_count": len(flow_spec.nodes),
                        "edge_count": len(flow_spec.edges),
                    },
                )

            # Step 5: Validation
            if progress_callback:
                await progress_callback(
                    "validation_start", {"message": "Validating flow specification..."}
                )

            validation_result = validate_flow_spec(flow_spec)

            if progress_callback:
                await progress_callback(
                    "validation_complete",
                    {
                        "is_valid": validation_result.is_valid,
                        "error_count": len(validation_result.errors),
                        "warning_count": len(validation_result.warnings),
                    },
                )

            # Step 6: Retry loop if validation fails
            max_retries = 3
            retry_count = 0

            while not validation_result.is_valid and retry_count < max_retries:
                await increment_validation_attempts(thread_id)
                retry_count += 1

                if progress_callback:
                    await progress_callback(
                        "retry_attempt",
                        {
                            "attempt": retry_count,
                            "max_attempts": max_retries,
                            "message": f"Fixing validation errors (attempt {retry_count}/{max_retries})...",
                        },
                    )

                # Retry Context Creator
                retry_context = create_retry_context(
                    conversation_history,
                    current_state,
                    flow_spec,
                    validation_result,
                    self.component_schemas,
                )

                # Retry Agent
                retry_agent = create_retry_agent()
                retry_result = await Runner.run(
                    starting_agent=retry_agent, input=retry_context, max_turns=1
                )
                corrected_flow_spec = retry_result.final_output

                if not isinstance(corrected_flow_spec, FlowSpec):
                    await set_last_error(
                        thread_id,
                        f"Retry agent failed to generate valid FlowSpec (attempt {retry_count})",
                    )
                    continue

                # Update flow spec and re-validate
                flow_spec = corrected_flow_spec
                validation_result = validate_flow_spec(flow_spec)

                if progress_callback:
                    await progress_callback(
                        "retry_validation",
                        {
                            "attempt": retry_count,
                            "is_valid": validation_result.is_valid,
                            "error_count": len(validation_result.errors),
                        },
                    )

            # Check if validation succeeded
            if not validation_result.is_valid:
                await set_last_error(
                    thread_id,
                    f"Flow validation failed after {max_retries} retry attempts",
                )
                return FlowGenerationResult(
                    success=False,
                    flow_spec=flow_spec,
                    plan=plan,
                    validation_result=validation_result,
                    error_message=f"Validation failed after {max_retries} attempts. Errors: {[e.message for e in validation_result.errors]}",
                )

            # Update state with validated flow spec
            await update_flow_spec(thread_id, flow_spec)

            # Step 7: Convert FlowSpec to Langflow JSON
            if progress_callback:
                await progress_callback(
                    "building", {"message": "Building Langflow JSON structure..."}
                )

            if not self.component_registry:
                return FlowGenerationResult(
                    success=False,
                    error_message="Component registry not initialized",
                )
            flow_json = build_flow_from_spec(flow_spec, self.component_registry)

            # Save generated flow to disk
            await self._save_flow_to_disk(flow_spec, flow_json)

            # Step 8: Create or update flow in Langflow
            current_state = await get_flow_state(thread_id)
            if current_state.flow_id:
                # Update existing flow
                if progress_callback:
                    await progress_callback(
                        "deploying",
                        {
                            "message": "Updating flow in Langflow...",
                            "flow_id": current_state.flow_id,
                        },
                    )
                api_result = await update_flow_with_retry(
                    current_state.flow_id, flow_json
                )
                flow_id = current_state.flow_id
            else:
                # Create new flow
                if progress_callback:
                    await progress_callback(
                        "deploying", {"message": "Creating flow in Langflow..."}
                    )
                api_result = await create_flow_with_retry(flow_json)
                flow_id_value = api_result.get("id")
                if not isinstance(flow_id_value, str):
                    return FlowGenerationResult(
                        success=False,
                        error_message="Invalid flow ID returned from Langflow API",
                    )
                flow_id = flow_id_value
                await update_flow_id(thread_id, flow_id)

            if progress_callback:
                await progress_callback(
                    "deployed",
                    {"message": "Flow deployed successfully!", "flow_id": flow_id},
                )

            # Step 9: Test execution
            if progress_callback:
                await progress_callback("testing", {"message": "Running flow test..."})

            test_result = None
            try:
                client = get_langflow_client()
                test_result = await client.test_flow(flow_id)

                if progress_callback:
                    await progress_callback(
                        "test_complete",
                        {
                            "success": test_result.get("success", True),
                            "output": test_result.get("output"),
                        },
                    )
            except Exception as e:
                # Test failure is not critical
                test_result = {"error": str(e), "success": False}
                if progress_callback:
                    await progress_callback("test_error", {"error": str(e)})

            return FlowGenerationResult(
                success=True,
                flow_id=flow_id,
                flow_spec=flow_spec,
                plan=plan,
                validation_result=validation_result,
                test_result=test_result,
            )

        except Exception as e:
            import traceback
            import logging

            logger = logging.getLogger(__name__)
            logger.error(f"Flow generation failed: {e}")
            logger.error(traceback.format_exc())
            await set_last_error(thread_id, str(e))
            return FlowGenerationResult(
                success=False, error_message=f"Flow generation failed: {str(e)}"
            )

    async def test_flow(
        self, thread_id: str, test_input: str = "Hello, this is a test"
    ) -> Dict[str, Any]:
        """
        Test the current flow with a test input.

        Args:
            thread_id: Thread ID to get flow from
            test_input: Test message to send

        Returns:
            Test execution results
        """
        try:
            current_state = await get_flow_state(thread_id)
            if not current_state.flow_id:
                return {"error": "No active flow found", "success": False}

            client = get_langflow_client()
            return await client.test_flow(current_state.flow_id, test_input)

        except Exception as e:
            return {"error": str(e), "success": False}

    async def get_flow_details(self, thread_id: str) -> Dict[str, Any]:
        """
        Get details of the current flow.

        Args:
            thread_id: Thread ID to get flow from

        Returns:
            Flow details
        """
        try:
            current_state = await get_flow_state(thread_id)
            if not current_state.flow_id:
                return {"error": "No active flow found"}

            client = get_langflow_client()
            return await client.get_flow(current_state.flow_id)

        except Exception as e:
            return {"error": str(e)}


# Global orchestrator instance
_orchestrator: Optional[FlowOrchestrator] = None


def get_orchestrator() -> FlowOrchestrator:
    """Get the global orchestrator instance."""
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = FlowOrchestrator()
    return _orchestrator
