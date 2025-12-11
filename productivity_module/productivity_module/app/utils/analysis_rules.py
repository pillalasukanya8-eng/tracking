# app/utils/analysis_rules.py
def analyze_low_productivity(score: float) -> tuple[str, str] | None:
    """
    If score < 40% → high severity alert.
    """
    if score < 40:
        return (
            "Low productivity detected — performance may be affected.",
            "high"
        )
    return None

def analyze_no_activity(total_minutes: int) -> tuple[str, str] | None:
    """
    If employee has no activity for the day.
    """
    if total_minutes == 0:
        return (
            "No activity recorded today — possible leave or inactive system.",
            "medium"
        )
    return None

def analyze_dropping_trend(s0, s1, s2) -> tuple[str, str] | None:
    """
    If productivity decreases for 3 days continuously.
    Example: 68 → 53 → 41
    """
    try:
        if s0 is not None and s1 is not None and s2 is not None:
            if s0 < s1 < s2:
                return (
                    f"Productivity dropping for 3 days ( {s2} → {s1} → {s0} ).",
                    "medium"
                )
    except:
        pass
    return None

def analyze_normal(score: float) -> tuple[str, str]:
    """
    Default insight when everything is normal.
    """
    return (
        f"Healthy productivity level: {score}%.",
        "low"
    )
