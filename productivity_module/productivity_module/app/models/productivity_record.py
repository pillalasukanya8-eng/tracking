# app/models/productivity_record.py
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class ProductivityRecord(Base):
    __tablename__ = "productivity_records"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, index=True, nullable=False)
    app_name = Column(String, nullable=True)
    website_url = Column(String, nullable=True)
    category = Column(String, nullable=False)                   # productive / unproductive / neutral
    duration = Column(Integer, nullable=False, default=0)       # seconds
    created_at = Column(DateTime(timezone=True), server_default=func.now())
