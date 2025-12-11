from sqlalchemy import Column, Integer, Date, DateTime, String, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, nullable=False)
    date = Column(Date, server_default=func.current_date())
    punch_in_time = Column(DateTime, nullable=True)
    punch_out_time = Column(DateTime, nullable=True)
    total_work_hours = Column(String, nullable=True)
    status = Column(String, default="Present")

