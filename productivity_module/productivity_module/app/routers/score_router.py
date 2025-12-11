# app/routers/score_router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.score_service import calculate_daily_score_for_employee
from app.schemas.productivity_score import ProductivityScoreResponse
from datetime import date

router = APIRouter(prefix="/score", tags=["score"])

@router.get("/{employee_id}", response_model=ProductivityScoreResponse)
def get_daily_score(employee_id: int, day: str | None = None, db: Session = Depends(get_db)):
    """
    GET /score/{employee_id}?day=2025-11-19
    If day not provided, uses today.
    """
    target_date = date.today() if not day else date.fromisoformat(day)
    score = calculate_daily_score_for_employee(db, employee_id, target_date)
    return score
