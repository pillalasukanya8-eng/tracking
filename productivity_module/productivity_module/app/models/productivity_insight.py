# app/models/productivity_insight.py
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class ProductivityInsight(Base):
    __tablename__ = "productivity_insights"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, index=True, nullable=True)
    insight = Column(String, nullable=False)
    severity = Column(String, nullable=False)    # low, medium, high
    created_at = Column(DateTime(timezone=True), server_default=func.now())
