# app/services/score_service.py
from sqlalchemy.orm import Session
from app.models.productivity_record import ProductivityRecord
from app.models.productivity_score import ProductivityScore
from datetime import date
from sqlalchemy import func

def calculate_daily_score_for_employee(db: Session, employee_id: int, target_date: date = None) -> ProductivityScore:
    """
    Calculate daily productivity score for an employee and store it in productivity_scores.
    Returns the created ProductivityScore DB object.
    """
    if target_date is None:
        target_date = date.today()

    # Sum durations for the given date
    # We use created_at date truncation by comparing date portion
    productive_seconds = db.query(func.coalesce(func.sum(ProductivityRecord.duration), 0)).filter(
        ProductivityRecord.employee_id == employee_id,
        func.date(ProductivityRecord.created_at) == target_date,
        ProductivityRecord.category == "productive"
    ).scalar() or 0

    total_seconds = db.query(func.coalesce(func.sum(ProductivityRecord.duration), 0)).filter(
        ProductivityRecord.employee_id == employee_id,
        func.date(ProductivityRecord.created_at) == target_date
    ).scalar() or 0

    productive_minutes = int(productive_seconds // 60)
    total_minutes = int(total_seconds // 60)
    score = (productive_seconds / total_seconds) * 100.0 if total_seconds > 0 else 0.0

    entry = ProductivityScore(
        employee_id=employee_id,
        team_id=None,
        department_id=None,
        productive_minutes=productive_minutes,
        total_minutes=total_minutes,
        score=round(score, 2),
        date=target_date
    )

    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry
