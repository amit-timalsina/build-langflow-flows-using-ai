"""
Component Registry module.

Provides caching, indexing, and querying of Langflow component metadata.
"""

import json
import logging
from pathlib import Path
from typing import Any, Optional

from app.langflow.node_library.fetcher import (
    fetch_components_from_langflow,
    fetch_components_from_langflow_sync,
    test_langflow_connection,
)
from app.langflow.node_library.schemas import ComponentMetadata

logger = logging.getLogger(__name__)


class ComponentRegistry:
    """
    Registry for Langflow components.

    Fetches components from Langflow API, caches them locally,
    and provides search/filter capabilities.
    """

    def __init__(self, cache_dir: Optional[Path] = None):
        """
        Initialize component registry.

        Args:
            cache_dir: Directory for caching component metadata.
                      Defaults to backend/node_library_cache/
        """
        self.components: dict[str, ComponentMetadata] = {}
        self.by_category: dict[str, list[str]] = {}
        self.by_base_class: dict[str, list[str]] = {}
        self.is_initialized = False

        # Set cache directory
        if cache_dir is None:
            backend_dir = Path(__file__).parent.parent.parent.parent
            cache_dir = backend_dir / "node_library_cache"

        self.cache_dir = cache_dir
        self.cache_file = cache_dir / "components.json"

    async def initialize(
        self,
        langflow_url: str = "http://localhost:7860",
        use_cache: bool = True,
        force_refresh: bool = False,
    ) -> bool:
        """
        Initialize registry by fetching components from Langflow.

        Args:
            langflow_url: Base URL of Langflow instance
            use_cache: If True, load from cache if available
            force_refresh: If True, ignore cache and fetch fresh

        Returns:
            True if initialization successful, False otherwise
        """
        if self.is_initialized and not force_refresh:
            logger.info("Registry already initialized")
            return True

        # Try to load from cache first
        if use_cache and not force_refresh and self.cache_file.exists():
            logger.info(f"Loading components from cache: {self.cache_file}")
            if self._load_from_cache():
                self.is_initialized = True
                return True

        # Test connection first
        logger.info(f"Testing Langflow connection: {langflow_url}")
        if not await test_langflow_connection(langflow_url):
            logger.error(f"Cannot connect to Langflow at {langflow_url}")
            return False

        # Fetch fresh data from API
        try:
            logger.info(f"Fetching components from Langflow: {langflow_url}")
            components_data = await fetch_components_from_langflow(langflow_url)

            # Parse and index components
            self._parse_components(components_data)

            # Save to cache
            self._save_to_cache()

            self.is_initialized = True
            logger.info(
                f"Registry initialized with {len(self.components)} components "
                f"across {len(self.by_category)} categories"
            )
            return True

        except Exception as e:
            logger.error(f"Failed to initialize registry: {e}")
            return False

    def initialize_sync(
        self,
        langflow_url: str = "http://localhost:7860",
        use_cache: bool = True,
        force_refresh: bool = False,
    ) -> bool:
        """
        Synchronous version of initialize.

        Args:
            langflow_url: Base URL of Langflow instance
            use_cache: If True, load from cache if available
            force_refresh: If True, ignore cache and fetch fresh

        Returns:
            True if initialization successful, False otherwise
        """
        if self.is_initialized and not force_refresh:
            logger.info("Registry already initialized")
            return True

        # Try to load from cache first
        if use_cache and not force_refresh and self.cache_file.exists():
            logger.info(f"Loading components from cache: {self.cache_file}")
            if self._load_from_cache():
                self.is_initialized = True
                return True

        # Fetch fresh data from API
        try:
            logger.info(f"Fetching components from Langflow (sync): {langflow_url}")
            components_data = fetch_components_from_langflow_sync(langflow_url)

            # Parse and index components
            self._parse_components(components_data)

            # Save to cache
            self._save_to_cache()

            self.is_initialized = True
            logger.info(
                f"Registry initialized with {len(self.components)} components "
                f"across {len(self.by_category)} categories"
            )
            return True

        except Exception as e:
            logger.error(f"Failed to initialize registry: {e}")
            return False

    def _parse_components(self, components_data: dict[str, Any]) -> None:
        """Parse component data from API and build indexes

        Expects format:
        {
            "category": {
                "component_name": {
                    "template": {...},
                    "description": "...",
                    ...
                }
            }
        }
        """
        for category, category_data in components_data.items():
            # The category_data is a dict of component_name -> component_data
            if not isinstance(category_data, dict):
                logger.warning(
                    f"Skipping invalid category '{category}': expected dict, got {type(category_data)}"
                )
                continue

            # Iterate over each component in the category
            for component_name, component_info in category_data.items():
                try:
                    # Add name to component data if not present
                    if isinstance(component_info, dict):
                        component_info["name"] = component_name

                    component = ComponentMetadata.from_api_component(component_info, category)

                    # Store in main dict by name
                    self.components[component.name] = component

                    # Index by category (store component NAMES, not objects)
                    if component.category:
                        if component.category not in self.by_category:
                            self.by_category[component.category] = []
                        self.by_category[component.category].append(component.name)

                    # Index by base class (store component NAMES, not objects)
                    for base_class in component.base_classes:
                        if base_class not in self.by_base_class:
                            self.by_base_class[base_class] = []
                        self.by_base_class[base_class].append(component.name)

                except Exception as e:
                    logger.warning(
                        f"Failed to parse component '{component_name}' in category {category}: {e}"
                    )
                    continue

    def _save_to_cache(self) -> None:
        """Save components to cache file"""
        try:
            self.cache_dir.mkdir(parents=True, exist_ok=True)

            cache_data = {
                "components": {
                    name: component.to_dict() for name, component in self.components.items()
                },
                "by_category": self.by_category,
                "by_base_class": self.by_base_class,
            }

            with open(self.cache_file, "w") as f:
                json.dump(cache_data, f, indent=2)

            logger.info(f"Saved component cache to {self.cache_file}")

        except Exception as e:
            logger.error(f"Failed to save cache: {e}")

    def _load_from_cache(self) -> bool:
        """Load components from cache file"""
        try:
            with open(self.cache_file) as f:
                cache_data = json.load(f)

            self.components = {
                name: ComponentMetadata.from_dict(data)
                for name, data in cache_data["components"].items()
            }
            self.by_category = cache_data["by_category"]
            self.by_base_class = cache_data["by_base_class"]

            logger.info(
                f"Loaded {len(self.components)} components from cache "
                f"({len(self.by_category)} categories)"
            )
            return True

        except Exception as e:
            logger.error(f"Failed to load from cache: {e}")
            return False

    def get_component(self, name: str) -> Optional[ComponentMetadata]:
        """
        Get component by display name.

        Args:
            name: Component display name (e.g., "OpenAI", "Pinecone")

        Returns:
            ComponentMetadata if found, None otherwise
        """
        return self.components.get(name)

    def get_by_category(self, category: str) -> list[ComponentMetadata]:
        """
        Get all components in a category.

        Args:
            category: Category name (e.g., "openai", "pinecone")

        Returns:
            List of ComponentMetadata objects
        """
        component_names = self.by_category.get(category, [])
        return [self.components[name] for name in component_names if name in self.components]

    def get_by_base_class(self, base_class: str) -> list[ComponentMetadata]:
        """
        Get all components with specific base class.

        Args:
            base_class: Base class name (e.g., "LanguageModel", "VectorStore")

        Returns:
            List of ComponentMetadata objects
        """
        component_names = self.by_base_class.get(base_class, [])
        return [self.components[name] for name in component_names if name in self.components]

    def search(self, query: str) -> list[ComponentMetadata]:
        """
        Search components by name or description.

        Args:
            query: Search query (case-insensitive)

        Returns:
            List of matching ComponentMetadata objects
        """
        query_lower = query.lower()
        results = []

        for component in self.components.values():
            if (
                query_lower in component.display_name.lower()
                or query_lower in component.description.lower()
                or query_lower in component.name.lower()
            ):
                results.append(component)

        return results

    def get_all_categories(self) -> list[str]:
        """Get list of all component categories"""
        return list(self.by_category.keys())

    def get_all_base_classes(self) -> list[str]:
        """Get list of all base classes"""
        return list(self.by_base_class.keys())

    def get_stats(self) -> dict[str, Any]:
        """Get registry statistics"""
        return {
            "total_components": len(self.components),
            "total_categories": len(self.by_category),
            "total_base_classes": len(self.by_base_class),
            "components_per_category": {
                category: len(names) for category, names in self.by_category.items()
            },
            "is_initialized": self.is_initialized,
        }

    def get_compatible_components(
        self,
        output_type: Optional[str] = None,
        input_type: Optional[str] = None,
    ) -> list[ComponentMetadata]:
        """
        Find components with compatible types.

        Args:
            output_type: Required output type (e.g., "Message", "VectorStore")
            input_type: Required input type

        Returns:
            List of matching components
        """
        results = []

        for component in self.components.values():
            match = True

            if output_type:
                has_output = any(
                    out.type == output_type or out.selected == output_type
                    for out in component.outputs
                )
                if not has_output:
                    match = False

            if input_type and match:
                has_input = any(inp.type == input_type for inp in component.inputs)
                if not has_input:
                    match = False

            if match:
                results.append(component)

        return results
