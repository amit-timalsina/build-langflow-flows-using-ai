"""
Component catalog generator.

Generates formatted catalogs of components for the Planner Agent to use when
designing Langflow workflows.
"""

import logging
from typing import Any, Optional

from app.langflow.node_library.registry import ComponentRegistry
from app.langflow.node_library.schemas import ComponentMetadata

logger = logging.getLogger(__name__)


def generate_component_catalog(
    registry: ComponentRegistry,
    categories: Optional[list[str]] = None,
    max_components_per_category: int = 10,
    include_inputs_outputs: bool = True,
) -> str:
    """
    Generate markdown catalog of components for Planner Agent.

    Args:
        registry: Initialized ComponentRegistry
        categories: List of categories to include (None = all)
        max_components_per_category: Max components to show per category
        include_inputs_outputs: Whether to include input/output details

    Returns:
        Formatted markdown catalog string
    """
    if not registry.is_initialized:
        logger.error("Registry not initialized")
        return "## Error: Component registry not initialized"

    catalog_lines = ["## Available Langflow Components\n"]

    # Get categories to include
    if categories is None:
        categories_to_show = registry.get_all_categories()
    else:
        categories_to_show = [c for c in categories if c in registry.by_category]

    # Sort categories alphabetically
    categories_to_show = sorted(categories_to_show)

    logger.info(f"Generating catalog for {len(categories_to_show)} categories")

    # Generate summary
    total_components = sum(len(registry.by_category[cat]) for cat in categories_to_show)
    catalog_lines.append(
        f"**Total:** {total_components} components across {len(categories_to_show)} categories\n"
    )

    # Generate per-category sections
    for category in categories_to_show:
        components = registry.get_by_category(category)

        if not components:
            continue

        # Limit components per category
        components_to_show = components[:max_components_per_category]
        has_more = len(components) > max_components_per_category

        # Category header
        catalog_lines.append(f"\n### {category.upper()} ({len(components)} components)")

        # Show each component
        for component in components_to_show:
            catalog_lines.append(f"\n#### {component.display_name}")
            catalog_lines.append(f"**Description:** {component.description}")

            if include_inputs_outputs:
                # Show key inputs
                if component.inputs:
                    input_summary = _format_inputs(component)
                    catalog_lines.append(f"**Inputs:** {input_summary}")

                # Show outputs
                if component.outputs:
                    output_summary = _format_outputs(component)
                    catalog_lines.append(f"**Outputs:** {output_summary}")

        if has_more:
            catalog_lines.append(
                f"\n*...and {len(components) - max_components_per_category} more {category} components*"
            )

    return "\n".join(catalog_lines)


def generate_category_summary(
    category: str, components: list[ComponentMetadata]
) -> str:
    """
    Generate brief summary for one category.

    Args:
        category: Category name
        components: List of components in category

    Returns:
        Markdown formatted summary
    """
    if not components:
        return f"### {category.upper()} (0 components)\n\nNo components available."

    lines = [f"### {category.upper()} ({len(components)} components)\n"]

    for component in components:
        lines.append(f"- **{component.display_name}**: {component.description}")

    return "\n".join(lines)


def generate_compact_catalog(
    registry: ComponentRegistry,
    categories: Optional[list[str]] = None,
) -> str:
    """
    Generate compact catalog (names only) for Planner.

    Useful when token limits are a concern.

    Args:
        registry: Initialized ComponentRegistry
        categories: List of categories to include (None = all)

    Returns:
        Compact markdown catalog
    """
    if not registry.is_initialized:
        return "# Error: Component registry not initialized"

    lines = ["# Available Components (Compact)\n"]

    # Get categories
    if categories is None:
        categories_to_show = registry.get_all_categories()
    else:
        categories_to_show = [c for c in categories if c in registry.by_category]

    categories_to_show = sorted(categories_to_show)

    for category in categories_to_show:
        components = registry.get_by_category(category)
        if not components:
            continue

        component_names = [c.display_name for c in components]
        lines.append(f"\n**{category.upper()}:** {', '.join(component_names)}")

    return "\n".join(lines)


def generate_essential_catalog(registry: ComponentRegistry) -> str:
    """
    Generate catalog with only essential/commonly-used categories.

    Good starting point for Planner without overwhelming with all 90+ categories.

    Args:
        registry: Initialized ComponentRegistry

    Returns:
        Catalog with essential categories
    """
    essential_categories = [
        "openai",
        "anthropic",
        "agents",
        "tools",
        "pinecone",
        "chroma",
        "embeddings",
        "textsplitters",
        "documentloaders",
        "input_output",
        "tavily",
        "serpapi",
        "wikipedia",
    ]

    return generate_component_catalog(
        registry,
        categories=essential_categories,
        max_components_per_category=5,
        include_inputs_outputs=True,
    )


def _format_inputs(component: ComponentMetadata) -> str:
    """Format component inputs for catalog"""
    if not component.inputs:
        return "None"

    # Show first 3 most important inputs
    important_inputs = []
    for inp in component.inputs:
        inp_str = f"`{inp.name}` ({inp.type})"
        if inp.options:
            inp_str += f" [options: {', '.join(str(opt) if isinstance(opt, dict) else opt for opt in inp.options)}]"
        important_inputs.append(inp_str)

    result = ", ".join(important_inputs)

    return result


def _format_outputs(component: ComponentMetadata) -> str:
    """Format component outputs for catalog"""
    if not component.outputs:
        return "None"

    output_strs = [f"`{out.name}` ({out.type})" for out in component.outputs]
    return ", ".join(output_strs)


def generate_rag_catalog(registry: ComponentRegistry) -> str:
    """
    Generate catalog focused on RAG (Retrieval Augmented Generation) components.

    Args:
        registry: Initialized ComponentRegistry

    Returns:
        RAG-focused catalog
    """
    rag_categories = [
        "documentloaders",
        "textsplitters",
        "embeddings",
        "pinecone",
        "chroma",
        "qdrant",
        "weaviate",
        "openai",
        "anthropic",
    ]

    return generate_component_catalog(
        registry,
        categories=rag_categories,
        max_components_per_category=8,
        include_inputs_outputs=True,
    )


def generate_agent_catalog(registry: ComponentRegistry) -> str:
    """
    Generate catalog focused on agent and tool components.

    Args:
        registry: Initialized ComponentRegistry

    Returns:
        Agent-focused catalog
    """
    agent_categories = [
        "agents",
        "tools",
        "toolkits",
        "crewai",
        "openai",
        "anthropic",
        "tavily",
        "serpapi",
        "wikipedia",
    ]

    return generate_component_catalog(
        registry,
        categories=agent_categories,
        max_components_per_category=8,
        include_inputs_outputs=True,
    )


def generate_full_catalog_for_planner(registry: ComponentRegistry) -> str:
    """
    Generate complete catalog with name + description only for Planner.

    This creates a compact catalog of ALL components (291+) with just names
    and one-line descriptions. Optimized for token efficiency (~7000-8000 tokens).

    Format:
    ### CATEGORY_NAME (N components)
    - **ComponentName**: One-line description
    - **ComponentName2**: One-line description
    ...

    Args:
        registry: Initialized ComponentRegistry

    Returns:
        Compact markdown catalog with all components
    """
    if not registry.is_initialized:
        logger.error("Registry not initialized")
        return "## Error: Component registry not initialized"

    catalog_lines = ["## Available Langflow Components (Full Catalog)\n"]

    # Get all categories
    categories_to_show = sorted(registry.get_all_categories())

    # Generate summary
    total_components = sum(len(registry.by_category[cat]) for cat in categories_to_show)
    catalog_lines.append(
        f"**Total:** {total_components} components across {len(categories_to_show)} categories\n"
    )

    logger.info(f"Generating full catalog for {total_components} components")

    # Generate per-category sections (compact format)
    for category in categories_to_show:
        components = registry.get_by_category(category)

        if not components:
            continue

        # Category header
        catalog_lines.append(f"\n### {category.upper()} ({len(components)} components)")

        # List each component compactly - USE REGISTRY NAME, NOT DISPLAY NAME!
        for comp_name, component in sorted(
            [
                (name, comp)
                for name, comp in registry.components.items()
                if comp in components
            ],
            key=lambda x: x[0],
        ):
            catalog_lines.append(
                f"- **{comp_name}** ({component.display_name}): {component.description}"
            )

    return "\n".join(catalog_lines)


def generate_detailed_schemas_for_components(
    registry: ComponentRegistry, component_names: list[str]
) -> dict[str, dict[str, Any]]:
    """
    Generate detailed input/output schemas for specific components.

    Used by Flow Generator Agent after Planner selects components.
    Returns detailed schemas only for the requested components.

    Args:
        registry: Initialized ComponentRegistry
        component_names: List of component names to get schemas for

    Returns:
        Dict mapping component_name -> {description, inputs, outputs}
    """
    if not registry.is_initialized:
        logger.error("Registry not initialized")
        return {}

    schemas = {}

    for component_name in component_names:
        component = registry.get_component(component_name)

        if not component:
            logger.warning(f"Component '{component_name}' not found in registry")
            continue

        # Build detailed schema
        schemas[component_name] = {
            "description": component.description,
            "inputs": [
                {
                    "name": inp.name,
                    "display_name": inp.display_name,
                    "type": inp.type,
                    "required": inp.required,
                    "options": inp.options if inp.options else None,
                }
                for inp in component.inputs
            ],
            "outputs": [
                {
                    "name": out.name,
                    "display_name": out.display_name,
                    "type": out.type,
                    "selected": out.selected,
                }
                for out in component.outputs
            ],
        }

    logger.info(f"Generated detailed schemas for {len(schemas)} components")
    return schemas
