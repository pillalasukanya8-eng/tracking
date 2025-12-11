# app/routers/insight_router.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.insight_service import generate_insight_for_employee
from app.schemas.productivity_insight import ProductivityInsightResponse

router = APIRouter(prefix="/insight", tags=["insight"])

@router.get("/{employee_id}", response_model=ProductivityInsightResponse)
def get_insight(employee_id: int, db: Session = Depends(get_db)):
    return generate_insight_for_employee(db, employee_id)
