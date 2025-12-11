from pydantic import BaseModel

class AppCategoryBase(BaseModel):
    name: str
    category_for: str
    type: str

class AppCategoryCreate(AppCategoryBase):
    pass

class AppCategoryResponse(AppCategoryBase):
    id: int

    model_config = {
        "from_attributes": True
    }
