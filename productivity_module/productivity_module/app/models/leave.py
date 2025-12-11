from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.core.database import Base

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, nullable=False)
    date = Column(Date, nullable=False)
    leave_type = Column(String, nullable=False)
    reason = Column(String, nullable=True)
    status = Column(String, default="Pending")  # Pending, Approved, Rejected
    approved_by = Column(Integer, nullable=True)

