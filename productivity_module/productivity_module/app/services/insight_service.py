# app/services/insight_service.py
from sqlalchemy.orm import Session
from datetime import date, timedelta
from app.models.productivity_score import ProductivityScore
from app.models.productivity_insight import ProductivityInsight

def generate_insight_for_employee(db: Session, employee_id: int) -> ProductivityInsight:
    """
    Very simple rule-based insights:
      - If latest score < 40 -> high severity "Low productivity"
      - If score decreased 3 days in a row -> medium severity "Dropping trend"
      - If latest total_minutes == 0 -> medium severity "No activity"
      - Else low severity "Normal"
    """
    # latest score
    latest = db.query(ProductivityScore).filter(
        ProductivityScore.employee_id == employee_id
    ).order_by(ProductivityScore.date.desc()).first()

    if not latest:
        insight_text = "No productivity score found for employee."
        severity = "medium"
    else:
        if latest.total_minutes == 0:
            insight_text = "No recorded activity today."
            severity = "medium"
        elif latest.score < 40.0:
            insight_text = "Low productivity detected — possible workload or distraction issue."
            severity = "high"
        else:
            # check dropping trend: last 3 days
            d0 = latest.date
            d1 = d0 - timedelta(days=1)
            d2 = d0 - timedelta(days=2)
            s0 = latest.score
            s1 = db.query(ProductivityScore.score).filter(ProductivityScore.employee_id == employee_id, ProductivityScore.date == d1).scalar()
            s2 = db.query(ProductivityScore.score).filter(ProductivityScore.employee_id == employee_id, ProductivityScore.date == d2).scalar()

            try:
                if s1 is not None and s2 is not None and s0 < s1 < s2:
                    insight_text = f"Productivity dropping for 3 consecutive days: {round(s2,2)} -> {round(s1,2)} -> {round(s0,2)}"
                    severity = "medium"
                else:
                    insight_text = "Productivity levels are within normal range."
                    severity = "low"
            except Exception:
                insight_text = "Productivity data available; no strong pattern detected."
                severity = "low"

    entry = ProductivityInsight(
        employee_id=employee_id,
        insight=insight_text,
        severity=severity
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry
