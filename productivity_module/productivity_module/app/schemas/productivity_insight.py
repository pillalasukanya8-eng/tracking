from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ProductivityInsightResponse(BaseModel):
    id: int
    employee_id: Optional[int]
    insight: str
    severity: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }
