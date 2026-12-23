# [< id=SRC-CAL-001 parent=ARCH-CAL-002 >>>
"""Expand RFC 5545 recurrence rules into occurrences inside a time window."""
import calendar
from datetime import datetime, timedelta

FREQUENCIES = ("DAILY", "WEEKLY", "MONTHLY", "YEARLY")


def parse_rule(text):
    """Parse a rule such as 'FREQ=WEEKLY;COUNT=4' into a dict with upper-case keys."""
    rule = {}
    for part in text.split(";"):
        key, _, value = part.partition("=")
        rule[key.strip().upper()] = value.strip()
    if rule.get("FREQ") not in FREQUENCIES:
        raise ValueError(f"unsupported FREQ: {rule.get('FREQ')}")
    return rule


def _add_months(moment, months):
    month_index = moment.month - 1 + months
    year = moment.year + month_index // 12
    month = month_index % 12 + 1
    day = min(moment.day, calendar.monthrange(year, month)[1])
    return moment.replace(year=year, month=month, day=day)


def _nth_occurrence(start, freq, n):
    # Always count from the start so that day-of-month clamping does not drift.
    if freq == "DAILY":
        return start + timedelta(days=n)
    if freq == "WEEKLY":
        return start + timedelta(weeks=n)
    if freq == "MONTHLY":
        return _add_months(start, n)
    return _add_months(start, 12 * n)


def occurrences(start, rule_text, window_start, window_end):
    """Return the start times of instances within [window_start, window_end)."""
    rule = parse_rule(rule_text)
    count = int(rule["COUNT"]) if "COUNT" in rule else None
    until = datetime.strptime(rule["UNTIL"], "%Y%m%dT%H%M%S") if "UNTIL" in rule else None
    result = []
    index = 0
    while True:
        if count is not None and index >= count:
            break
        current = _nth_occurrence(start, rule["FREQ"], index)
        if until is not None and current > until:
            break
        if current >= window_end:
            break
        if current >= window_start:
            result.append(current)
        index += 1
    return result


# >]
