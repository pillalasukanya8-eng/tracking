from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ProductivityRecordBase(BaseModel):
    employee_id: int
    app_name: Optional[str] = None
    website_url: Optional[str] = None
    duration: int

class ProductivityRecordCreate(ProductivityRecordBase):
    pass

class ProductivityRecordResponse(ProductivityRecordBase):
    id: int
    category: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }
