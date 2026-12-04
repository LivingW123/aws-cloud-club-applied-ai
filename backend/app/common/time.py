"""Houston time helpers."""

from datetime import date, datetime

from app.config import settings


def now() -> datetime:
    return datetime.now(settings.tz)


def today() -> date:
    return now().date()
