from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.attendance_schema import PunchInSchema, PunchOutSchema, AttendanceResponse
from app.services.attendance_service import punch_in, punch_out

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/punch-in", response_model=AttendanceResponse)
def punch_in_api(data: PunchInSchema, db: Session = Depends(get_db)):
    return punch_in(db, data.employee_id)


@router.post("/punch-out", response_model=AttendanceResponse)
def punch_out_api(data: PunchOutSchema, db: Session = Depends(get_db)):
    return punch_out(db, data.employee_id)

