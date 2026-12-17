"""Small standalone example of calendar-aware AI usage reporting."""

from calendar import monthrange
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
from typing import Iterable
from zoneinfo import ZoneInfo


@dataclass(frozen=True)
class Event:
    timestamp: datetime
    tokens: int

    def __post_init__(self) -> None:
        if self.timestamp.utcoffset() is None:
            raise ValueError("Event timestamp must include a time zone")
        if type(self.tokens) is not int or self.tokens < 0:
            raise ValueError("Token count must be a non-negative integer")


@dataclass(frozen=True)
class Summary:
    month: str
    total: int
    today: int | None
    estimated_month_end: int | None


def summarize(events: Iterable[Event], *, as_of: datetime, zone: str) -> Summary:
    """Use one reporting calendar and count only events visible at the cutoff."""
    if as_of.utcoffset() is None:
        raise ValueError("Cutoff must include a time zone")
    tz = ZoneInfo(zone)
    cutoff = as_of.astimezone(timezone.utc)
    day = as_of.astimezone(tz).date()
    total = 0
    today = None
    observed = False
    for event in events:
        if event.timestamp.astimezone(timezone.utc) > cutoff:
            continue
        local = event.timestamp.astimezone(tz).date()
        if (local.year, local.month) != (day.year, day.month):
            continue
        observed = True
        total += event.tokens
        if local == day:
            today = (today or 0) + event.tokens

    days = monthrange(day.year, day.month)[1]
    estimate = round(Fraction(total * days, day.day)) if observed else None
    return Summary(day.strftime("%Y-%m"), total, today, estimate)


if __name__ == "__main__":
    sample = [Event(datetime.fromisoformat("2026-12-31T15:30:00+00:00"), 150)]
    cutoff = datetime.fromisoformat("2027-01-01T00:30:00+09:00")
    for zone in ("UTC", "Asia/Seoul"):
        print(zone, summarize(sample, as_of=cutoff, zone=zone))
