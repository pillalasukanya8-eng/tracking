from sqlalchemy.orm import Session
from datetime import datetime
from app.models.attendance import Attendance
from app.utils.time_calc import calculate_hours

def punch_in(db: Session, employee_id: int):
    today_record = (
        db.query(Attendance)
        .filter(Attendance.employee_id == employee_id)
        .filter(Attendance.date == datetime.now().date())
        .first()
    )

    if today_record:
        return today_record  # Already punched in

    new_record = Attendance(
        employee_id=employee_id,
        punch_in_time=datetime.now(),
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


def punch_out(db: Session, employee_id: int):
    record = (
        db.query(Attendance)
        .filter(Attendance.employee_id == employee_id)
        .filter(Attendance.date == datetime.now().date())
        .first()
    )

    if not record:
        return None  # No punch-in found

    record.punch_out_time = datetime.now()
    record.total_work_hours = calculate_hours(record.punch_in_time, record.punch_out_time)

    db.commit()
    db.refresh(record)
    return record

