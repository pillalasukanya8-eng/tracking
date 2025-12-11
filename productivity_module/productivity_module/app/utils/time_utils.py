# app/utils/time_utils.py
from datetime import datetime

def seconds_to_minutes(seconds: int) -> int:
    """Convert seconds to whole minutes."""
    if seconds <= 0:
        return 0
    return seconds // 60

def minutes_to_seconds(minutes: int) -> int:
    """Convert minutes to seconds."""
    if minutes <= 0:
        return 0
    return minutes * 60

def format_duration(seconds: int) -> str:
    """Return time like 2h 15m 10s."""
    if seconds <= 0:
        return "0s"
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60

    parts = []
    if h > 0:
        parts.append(f"{h}h")
    if m > 0:
        parts.append(f"{m}m")
    if s > 0:
        parts.append(f"{s}s")

    return " ".join(parts)

def to_date(dt) -> str:
    """Return YYYY-MM-DD."""
    if isinstance(dt, datetime):
        return dt.date().isoformat()
    return str(dt)

def safe_div(numerator: float, denominator: float) -> float:
    """Prevent division by zero."""
    if denominator == 0:
        return 0.0
    return numerator / denominator
