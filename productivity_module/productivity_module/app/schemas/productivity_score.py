from pydantic import BaseModel
from datetime import date
from typing import Optional

class ProductivityScoreResponse(BaseModel):
    id: int
    employee_id: Optional[int]
    team_id: Optional[int]
    department_id: Optional[int]
    productive_minutes: int
    total_minutes: int
    score: float
    date: date

    model_config = {
        "from_attributes": True
    }
