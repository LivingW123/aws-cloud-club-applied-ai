"""Dining data contracts shared by the scraper, tools and app. Agree on changes as a team."""

from datetime import date, time
from typing import Literal

from pydantic import Field

from app.common.sources import Source

Meal = Literal["breakfast", "lunch", "dinner"]


class MenuItem(Source):
    servery: str
    date: date
    meal: Meal
    dish: str
    station: str | None = None
    # e.g. ["vegetarian", "vegan", "gluten-free"]
    dietary_tags: list[str] = Field(default_factory=list)


class ServeryHours(Source):
    servery: str
    date: date
    meal: Meal
    opens_at: time
    closes_at: time
