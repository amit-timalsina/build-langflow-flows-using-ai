"""Langflow API client for flow management and execution."""

import asyncio
import os
from typing import Any, Dict, Optional

import httpx


class LangflowAPIClient:
    """Client for interacting with Langflow API."""

    def __init__(
        self,
        base_url: str = "http://localhost:7860",
        api_key: Optional[str] = None,
    ):
        """
        Initialize the Langflow API client.

        Args:
            base_url: Base URL of the Langflow instance
            api_key: API key for authentication (if None, reads from LANGFLOW_API_KEY env var)
        """
        self.base_url = base_url.rstrip("/")
        # Read from environment variable if not provided
        self.api_key = api_key or os.getenv("LANGFLOW_API_KEY", "")
        self.headers = {"x-api-key": self.api_key}

    async def create_flow(self, flow_json: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new flow in Langflow.

        Args:
            flow_json: Complete flow JSON

        Returns:
            API response with flow details

        Raises:
            httpx.HTTPError: If API request fails
        """
        url = f"{self.base_url}/api/v1/flows/"

        async with httpx.AsyncClient() as client:
            response = await client.post(
                url, json=flow_json, headers=self.headers, timeout=30.0
            )
            response.raise_for_status()
            return response.json()

    async def update_flow(
        self, flow_id: str, flow_json: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Update an existing flow in Langflow.

        Args:
            flow_id: ID of the flow to update
            flow_json: Updated flow JSON

        Returns:
            API response with updated flow details

        Raises:
            httpx.HTTPError: If API request fails
        """
        url = f"{self.base_url}/api/v1/flows/{flow_id}"

        async with httpx.AsyncClient() as client:
            response = await client.patch(
                url, json=flow_json, headers=self.headers, timeout=30.0
            )
            response.raise_for_status()
            return response.json()

    async def get_flow(self, flow_id: str) -> Dict[str, Any]:
        """
        Get flow details from Langflow.

        Args:
            flow_id: ID of the flow to retrieve

        Returns:
            Flow details from API

        Raises:
            httpx.HTTPError: If API request fails
        """
        url = f"{self.base_url}/api/v1/flows/{flow_id}"

        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=self.headers, timeout=30.0)
            response.raise_for_status()
            return response.json()

    async def run_flow(
        self, flow_id: str, inputs: Dict[str, Any], session_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Run a flow with given inputs.

        Args:
            flow_id: ID of the flow to run
            inputs: Input data for the flow
            session_id: Optional session ID for stateful flows

        Returns:
            Flow execution results

        Raises:
            httpx.HTTPError: If API request fails
        """
        url = f"{self.base_url}/api/v1/run/{flow_id}"

        payload = {
            "inputs": inputs,
            "outputs": None,  # Get all outputs
            "session_id": session_id,
            "tweaks": None,
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                url,
                json=payload,
                headers=self.headers,
                timeout=60.0,  # Longer timeout for execution
            )
            response.raise_for_status()
            return response.json()

    async def test_flow(
        self, flow_id: str, test_input: str = "Hello, this is a test message"
    ) -> Dict[str, Any]:
        """
        Test a flow with a simple input message.

        Args:
            flow_id: ID of the flow to test
            test_input: Test message to send

        Returns:
            Test execution results
        """
        inputs = {"message": test_input}

        return await self.run_flow(flow_id, inputs)

    async def health_check(self) -> bool:
        """
        Check if Langflow API is healthy.

        Returns:
            True if API is accessible, False otherwise
        """
        try:
            url = f"{self.base_url}/api/v1/health"
            async with httpx.AsyncClient() as client:
                response = await client.get(url, timeout=10.0)
                return response.status_code == 200
        except Exception:
            return False


# Global client instance
_langflow_client: Optional[LangflowAPIClient] = None


def get_langflow_client() -> LangflowAPIClient:
    """Get the global Langflow API client instance."""
    global _langflow_client
    if _langflow_client is None:
        _langflow_client = LangflowAPIClient()
    return _langflow_client


async def create_flow_with_retry(
    flow_json: Dict[str, Any], max_retries: int = 3
) -> Dict[str, Any]:
    """
    Create a flow with retry logic and exponential backoff.

    Args:
        flow_json: Complete flow JSON
        max_retries: Maximum number of retry attempts

    Returns:
        API response with flow details

    Raises:
        Exception: If all retries fail
    """
    client = get_langflow_client()

    for attempt in range(max_retries):
        try:
            return await client.create_flow(flow_json)
        except httpx.HTTPError as e:
            if attempt < max_retries - 1:
                wait_time = 2**attempt  # Exponential backoff
                await asyncio.sleep(wait_time)
                continue
            else:
                raise Exception(
                    f"Failed to create flow after {max_retries} attempts: {str(e)}"
                )
        except Exception:
            if attempt < max_retries - 1:
                wait_time = 2**attempt
                await asyncio.sleep(wait_time)
                continue
            else:
                raise


async def update_flow_with_retry(
    flow_id: str, flow_json: Dict[str, Any], max_retries: int = 3
) -> Dict[str, Any]:
    """
    Update a flow with retry logic and exponential backoff.

    Args:
        flow_id: ID of the flow to update
        flow_json: Updated flow JSON
        max_retries: Maximum number of retry attempts

    Returns:
        API response with updated flow details

    Raises:
        Exception: If all retries fail
    """
    client = get_langflow_client()

    for attempt in range(max_retries):
        try:
            return await client.update_flow(flow_id, flow_json)
        except httpx.HTTPError as e:
            if attempt < max_retries - 1:
                wait_time = 2**attempt
                await asyncio.sleep(wait_time)
                continue
            else:
                raise Exception(
                    f"Failed to update flow after {max_retries} attempts: {str(e)}"
                )
        except Exception:
            if attempt < max_retries - 1:
                wait_time = 2**attempt
                await asyncio.sleep(wait_time)
                continue
            else:
                raise
