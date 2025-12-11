# app/models/app_category.py
from sqlalchemy import Column, Integer, String
from app.core.database import Base

class AppCategory(Base):
    __tablename__ = "app_categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)            # VS Code, chrome, docs.google.com
    category_for = Column(String, nullable=False)                # "app" or "website"
    type = Column(String, nullable=False)                        # "productive", "unproductive", "neutral"
