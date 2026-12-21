"""Time-window helpers.

A report dated ``D`` covers the previous full calendar day in the configured
timezone (Asia/Shanghai by default). That makes a report reproducible: running
at 00:05 or 10:00 on ``D`` sees exactly the same GitHub events. The GitHub
Search API qualifiers only accept dates, so we query a wider UTC range and
filter the exact timestamps client-side.
"""
from __future__ import annotations

from datetime import date, datetime, time, timedelta, timezone
from typing import Any, Dict, Tuple

UTC = timezone.utc


def get_timezone(name: str) -> timezone:
    name = (name or "Asia/Shanghai").strip()
    if name.upper() in ("UTC", "Z", "GMT"):
        return timezone.utc
    # Avoid depending on a system tzdata package on Windows. AI infra projects
    # are global, but the default digest is explicitly Beijing time.
    if name in ("Asia/Shanghai", "Asia/Chongqing", "Asia/Harbin", "PRC"):
        return timezone(timedelta(hours=8))
    try:
        from zoneinfo import ZoneInfo  # type: ignore

        return ZoneInfo(name)  # type: ignore[return-value]
    except Exception as exc:  # noqa: BLE001
        raise ValueError("unknown timezone: %s (%s)" % (name, exc))


def now_local(timezone_name: str = "Asia/Shanghai") -> datetime:
    return datetime.now(get_timezone(timezone_name))


def resolve_report_day(
    day: Any = None,
    lag: int = 0,
    timezone_name: str = "Asia/Shanghai",
    now: Any = None,
) -> str:
    """Resolve the report date in the digest timezone, not the runner's.

    GitHub-hosted runners run in UTC. At 00:30 Beijing time the UTC date is
    still the previous day, so using the runner clock would generate the wrong
    report date. Scheduled runs at 10:00 Beijing happen to align, but manual
    runs can be at any hour.
    """
    if day:
        base = date.fromisoformat(str(day))
    else:
        tz = get_timezone(timezone_name)
        current = now if now is not None else datetime.now(tz)
        if current.tzinfo is None:
            current = current.replace(tzinfo=UTC)
        base = current.astimezone(tz).date()
    return (base - timedelta(days=int(lag or 0))).isoformat()


def parse_iso(value: Any) -> datetime:
    """Parse a GitHub timestamp (e.g. ``2026-12-21T16:19:46Z``) to UTC."""
    if isinstance(value, datetime):
        dt = value
    else:
        text = str(value or "").strip()
        if not text:
            raise ValueError("empty timestamp")
        if text.endswith("Z"):
            text = text[:-1] + "+00:00"
        dt = datetime.fromisoformat(text)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def report_window(day: str, timezone_name: str = "Asia/Shanghai") -> Dict[str, Any]:
    """Return the previous full local day for a report dated ``day``."""
    report_day = date.fromisoformat(day)
    tz = get_timezone(timezone_name)
    start_local = datetime.combine(report_day - timedelta(days=1), time.min, tzinfo=tz)
    end_local = datetime.combine(report_day, time.min, tzinfo=tz)
    start_utc = start_local.astimezone(UTC)
    end_utc = end_local.astimezone(UTC)
    # Search qualifiers use YYYY-MM-DD (interpreted by GitHub in UTC).
    # Query every UTC calendar date touched by the window, then filter exact times.
    return {
        "day": day,
        "tz": tz,
        "tz_name": timezone_name,
        "start_local": start_local,
        "end_local": end_local,
        "start_utc": start_utc,
        "end_utc": end_utc,
        "search_start": start_utc.date().isoformat(),
        "search_end": (end_utc - timedelta(seconds=1)).date().isoformat(),
        "label": "%s 00:00 – %s 00:00（%s）"
        % (
            start_local.strftime("%Y-%m-%d"),
            end_local.strftime("%Y-%m-%d"),
            timezone_name,
        ),
    }


def in_window(value: Any, start_utc: datetime, end_utc: datetime) -> bool:
    if not value:
        return False
    try:
        ts = parse_iso(value)
    except (TypeError, ValueError):
        return False
    return start_utc <= ts < end_utc


def short_time(value: Any) -> str:
    if not value:
        return ""
    try:
        return parse_iso(value).strftime("%Y-%m-%d %H:%M UTC")
    except (TypeError, ValueError):
        return ""


def window_iso(window: Dict[str, Any]) -> Tuple[str, str]:
    return window["start_utc"].isoformat(), window["end_utc"].isoformat()
