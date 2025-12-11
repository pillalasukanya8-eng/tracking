from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.leave_schema import LeaveApplySchema, LeaveApproveSchema, LeaveResponse
from app.services.leave_service import apply_leave, approve_leave

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/apply", response_model=LeaveResponse)
def apply_leave_api(data: LeaveApplySchema, db: Session = Depends(get_db)):
    return apply_leave(db, data)


@router.post("/approve", response_model=LeaveResponse)
def approve_leave_api(data: LeaveApproveSchema, db: Session = Depends(get_db)):
    return approve_leave(db, data.leave_id, data.approved_by, data.status)

