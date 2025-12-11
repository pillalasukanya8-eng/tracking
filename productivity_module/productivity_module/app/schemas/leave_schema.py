from pydantic import BaseModel
from datetime import date

class LeaveApplySchema(BaseModel):
    employee_id: int
    date: date
    leave_type: str
    reason: str | None = None

class LeaveApproveSchema(BaseModel):
    leave_id: int
    approved_by: int
    status: str   # Approved or Rejected

class LeaveResponse(BaseModel):
    id: int
    employee_id: int
    date: date
    leave_type: str
    reason: str | None
    status: str
    approved_by: int | None

    class Config:
        from_attributes = True


