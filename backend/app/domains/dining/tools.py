"""Dining tools the agent can call.

TODO (tools): read from Postgres instead of returning empty lists; add add_favorite.
"""

from datetime import date

from pydantic_ai import FunctionToolset

from app.domains.dining.models import Meal, MenuItem, ServeryHours

dining_toolset = FunctionToolset()


@dining_toolset.tool_plain
async def get_menus(
    day: date,
    meal: Meal | None = None,
    servery: str | None = None,
    tags: list[str] | None = None,
) -> list[MenuItem]:
    """Menu items for a day, optionally filtered by meal, servery and dietary tags."""
    return []


@dining_toolset.tool_plain
async def get_servery_hours(day: date, servery: str | None = None) -> list[ServeryHours]:
    """Opening hours for each servery and meal on a day."""
    return []
