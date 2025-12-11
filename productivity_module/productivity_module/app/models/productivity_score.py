# app/models/productivity_score.py
from sqlalchemy import Column, Integer, Float, Date
from app.core.database import Base

class ProductivityScore(Base):
    __tablename__ = "productivity_scores"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, index=True, nullable=True)
    team_id = Column(Integer, nullable=True)
    department_id = Column(Integer, nullable=True)

    productive_minutes = Column(Integer, nullable=False, default=0)
    total_minutes = Column(Integer, nullable=False, default=0)
    score = Column(Float, nullable=False, default=0.0)

    date = Column(Date, nullable=False)
