# app/routers/category_router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.app_category import AppCategory
from app.schemas.app_category import AppCategoryCreate, AppCategoryResponse

router = APIRouter(prefix="/category", tags=["category"])

@router.post("/", response_model=AppCategoryResponse)
def create_category(data: AppCategoryCreate, db: Session = Depends(get_db)):
    # avoid duplicate exact name+category_for
    existing = db.query(AppCategory).filter(
        AppCategory.name.ilike(data.name),
        AppCategory.category_for == data.category_for
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists for this app/website.")

    c = AppCategory(name=data.name, category_for=data.category_for, type=data.type)
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

@router.get("/", response_model=list[AppCategoryResponse])
def list_categories(db: Session = Depends(get_db)):
    return db.query(AppCategory).order_by(AppCategory.name).all()
