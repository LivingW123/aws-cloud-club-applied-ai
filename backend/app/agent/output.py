"""Structured output the agent must return."""

from pydantic import BaseModel, Field

from app.common.sources import Source


class Answer(BaseModel):
    answer: str
    sources: list[Source] = Field(default_factory=list)
