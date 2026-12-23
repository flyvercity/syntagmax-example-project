# [< id=SRC-REM-001 parent=ARCH-REM-001 >>>
"""Compute reminder trigger times from offsets before an item's start."""
from datetime import timedelta

UNITS = {"minutes": timedelta(minutes=1), "hours": timedelta(hours=1), "days": timedelta(days=1)}


def trigger_times(item_start, offsets):
    """Return sorted trigger times for (amount, unit) offsets before item_start."""
    times = []
    for amount, unit in offsets:
        if unit not in UNITS:
            raise ValueError(f"unknown unit: {unit}")
        times.append(item_start - amount * UNITS[unit])
    return sorted(times)


# >]

# [< id=SRC-REM-002 parent=ARCH-REM-002 >>>
"""Compute the next fire time of a snoozed reminder."""
from datetime import timedelta

SNOOZE_INTERVALS_MINUTES = (5, 10, 15, 30, 60)
DEFAULT_SNOOZE_MINUTES = 10


def snooze_until(now, minutes=DEFAULT_SNOOZE_MINUTES):
    """Return the time at which a snoozed reminder fires again."""
    if minutes not in SNOOZE_INTERVALS_MINUTES:
        raise ValueError(f"snooze interval must be one of {SNOOZE_INTERVALS_MINUTES}")
    return now + timedelta(minutes=minutes)


# >]
