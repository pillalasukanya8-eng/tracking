# app/routers/record_router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.productivity_record import ProductivityRecord
from app.schemas.productivity_record import ProductivityRecordCreate, ProductivityRecordResponse
from app.services.categorize_service import get_category

router = APIRouter(prefix="/record", tags=["record"])

@router.post("/", response_model=ProductivityRecordResponse)
def add_record(payload: ProductivityRecordCreate, db: Session = Depends(get_db)):
    # determine category
    category = get_category(db, app_name=payload.app_name, website=payload.website_url)

    rec = ProductivityRecord(
        employee_id=payload.employee_id,
        app_name=payload.app_name,
        website_url=payload.website_url,
        duration=payload.duration,
        category=category
    )

    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec

@router.get("/employee/{employee_id}", response_model=list[ProductivityRecordResponse])
def get_records_for_employee(employee_id: int, db: Session = Depends(get_db)):
    return db.query(ProductivityRecord).filter(ProductivityRecord.employee_id == employee_id).order_by(ProductivityRecord.created_at.desc()).all()
