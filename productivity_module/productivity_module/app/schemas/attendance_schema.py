from pydantic import BaseModel
from datetime import datetime, date

class PunchInSchema(BaseModel):
    employee_id: int

class PunchOutSchema(BaseModel):
    employee_id: int

class AttendanceResponse(BaseModel):
    id: int
    employee_id: int
    date: date
    punch_in_time: datetime | None
    punch_out_time: datetime | None
    total_work_hours: str | None
    status: str

    class Config:
        from_attributes = True

