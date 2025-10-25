"""
Component fetcher module.

Queries Langflow API to retrieve component metadata for all available components.

Note: Langflow 1.5+ requires authentication. Set LANGFLOW_API_KEY environment
variable or pass api_key parameter. Alternatively, run Langflow with
LANGFLOW_SKIP_AUTH_AUTO_LOGIN=true for local development.
"""

import logging
import os
from typing import Any, Optional

import httpx

logger = logging.getLogger(__name__)

# Default Langflow API configuration
DEFAULT_LANGFLOW_URL = "http://localhost:7860"
DEFAULT_TIMEOUT = 30.0


async def fetch_components_from_langflow(
    base_url: str = DEFAULT_LANGFLOW_URL,
    timeout: float = DEFAULT_TIMEOUT,
    api_key: Optional[str] = None,
) -> dict[str, Any]:
    """
    Fetch all components from Langflow API.

    Args:
        base_url: Base URL of Langflow instance
        timeout: Request timeout in seconds
        api_key: Langflow API key (if None, will try LANGFLOW_API_KEY env var)

    Returns:
        Dictionary mapping category names to component data:
        {
            "openai": {
                "components": [...]
            },
            "pinecone": {
                "components": [...]
            },
            ...
        }

    Raises:
        httpx.HTTPError: If API request fails
        ValueError: If response format is invalid

    Note:
        Langflow 1.5+ requires authentication. Either:
        - Pass api_key parameter
        - Set LANGFLOW_API_KEY environment variable
        - Run Langflow with LANGFLOW_SKIP_AUTH_AUTO_LOGIN=true
    """
    # Use /api/v1/all endpoint (requires auth in Langflow 1.5+)
    components_url = f"{base_url}/api/v1/all"

    # Get API key from parameter or environment
    if api_key is None:
        api_key = os.getenv("LANGFLOW_API_KEY", "")

    logger.info(f"Fetching components from Langflow API: {components_url}")
    logger.info(f"API Key: {'Present' if api_key else 'Not set (may require auth)'}")

    try:
        headers = {}
        if api_key:
            headers["x-api-key"] = api_key

        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(components_url, headers=headers)

            # Check for auth errors
            if response.status_code == 403:
                error_msg = "Langflow API requires authentication (v1.5+). "
                error_msg += "Set LANGFLOW_API_KEY environment variable or pass api_key parameter. "
                error_msg += "For local dev, run: LANGFLOW_SKIP_AUTH_AUTO_LOGIN=true langflow run"
                logger.error(error_msg)
                raise ValueError(error_msg)

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, dict):
                raise ValueError(f"Expected dict response, got {type(data)}")

            logger.info(f"Successfully fetched {len(data)} component categories")

            # Log some statistics
            total_components = 0
            for category_data in data.values():
                if isinstance(category_data, dict) and "components" in category_data:
                    total_components += len(category_data["components"])

            logger.info(f"Total components across all categories: {total_components}")

            return data

    except httpx.TimeoutException as e:
        logger.error(f"Timeout fetching components from {components_url}: {e}")
        raise
    except httpx.HTTPError as e:
        logger.error(f"HTTP error fetching components: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error fetching components: {e}")
        raise


async def fetch_component_by_name(
    component_name: str,
    base_url: str = DEFAULT_LANGFLOW_URL,
    timeout: float = DEFAULT_TIMEOUT,
    api_key: Optional[str] = None,
) -> Optional[dict[str, Any]]:
    """
    Fetch single component by name.

    Args:
        component_name: Name of component to fetch
        base_url: Base URL of Langflow instance
        timeout: Request timeout in seconds
        api_key: Langflow API key (optional)

    Returns:
        Component data dictionary if found, None otherwise
    """
    try:
        all_components = await fetch_components_from_langflow(base_url, timeout, api_key)

        # Search across all categories
        # Response format: {"category": {"components": [...]}}
        for category, category_data in all_components.items():
            if isinstance(category_data, dict) and "components" in category_data:
                for component in category_data["components"]:
                    if component.get("name") == component_name:
                        logger.info(f"Found component '{component_name}' in category '{category}'")
                        return component

        logger.warning(f"Component '{component_name}' not found")
        return None

    except Exception as e:
        logger.error(f"Error fetching component '{component_name}': {e}")
        return None


async def test_langflow_connection(
    base_url: str = DEFAULT_LANGFLOW_URL,
    timeout: float = 5.0,
) -> bool:
    """
    Test if Langflow API is accessible.

    Args:
        base_url: Base URL of Langflow instance
        timeout: Request timeout in seconds

    Returns:
        True if connection successful, False otherwise
    """
    try:
        health_url = f"{base_url}/api/v1/version"

        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(health_url)
            response.raise_for_status()

            logger.info(f"Langflow connection successful: {base_url}")
            return True

    except Exception as e:
        logger.warning(f"Cannot connect to Langflow at {base_url}: {e}")
        return False


def fetch_components_from_langflow_sync(
    base_url: str = DEFAULT_LANGFLOW_URL,
    timeout: float = DEFAULT_TIMEOUT,
    api_key: Optional[str] = None,
) -> dict[str, Any]:
    """
    Synchronous version of fetch_components_from_langflow.

    Args:
        base_url: Base URL of Langflow instance
        timeout: Request timeout in seconds
        api_key: Langflow API key (optional)

    Returns:
        Dictionary mapping category names to component data

    Raises:
        httpx.HTTPError: If API request fails
    """
    components_url = f"{base_url}/api/v1/all"

    # Get API key from parameter or environment
    if api_key is None:
        api_key = os.getenv("LANGFLOW_API_KEY", "")

    logger.info(f"Fetching components from Langflow API (sync): {components_url}")

    try:
        headers = {}
        if api_key:
            headers["x-api-key"] = api_key

        with httpx.Client(timeout=timeout) as client:
            response = client.get(components_url, headers=headers)

            # Check for auth errors
            if response.status_code == 403:
                error_msg = "Langflow API requires authentication (v1.5+). "
                error_msg += "Set LANGFLOW_API_KEY environment variable or pass api_key parameter."
                logger.error(error_msg)
                raise ValueError(error_msg)

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, dict):
                raise ValueError(f"Expected dict response, got {type(data)}")

            logger.info(f"Successfully fetched {len(data)} component categories")

            return data

    except httpx.TimeoutException as e:
        logger.error(f"Timeout fetching components from {components_url}: {e}")
        raise
    except httpx.HTTPError as e:
        logger.error(f"HTTP error fetching components: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error fetching components: {e}")
        raise
