"""Every tool result and answer carries where the data came from and when."""

from datetime import datetime

from pydantic import BaseModel


class Source(BaseModel):
    source_url: str
    fetched_at: datetime
