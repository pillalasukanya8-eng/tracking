from sqlalchemy.orm import Session
from app.models.leave import LeaveRequest

def apply_leave(db: Session, data):
    leave = LeaveRequest(
        employee_id=data.employee_id,
        date=data.date,
        leave_type=data.leave_type,
        reason=data.reason
    )
    db.add(leave)
    db.commit()
    db.refresh(leave)
    return leave


def approve_leave(db: Session, leave_id: int, approved_by: int, status: str):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave:
        return None

    leave.status = status
    leave.approved_by = approved_by
    db.commit()
    db.refresh(leave)
    return leave

