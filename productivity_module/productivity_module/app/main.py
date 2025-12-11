# app/main.py
from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import category_router, record_router, score_router, insight_router,attendance_router,leave_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Productivity Tracking Module",
    description="Categorization, Productivity Scoring, AI Insights",
    version="1.0.0"
)

# Include routers
app.include_router(category_router.router)
app.include_router(record_router.router)
app.include_router(score_router.router)
app.include_router(insight_router.router)
app.include_router(attendance_router.router , prefix="/attendance", tags=["Attendance"])
app.include_router(leave_router.router, prefix="/leave", tags=["Leave"])

@app.get("/")
def home():
    return {
        "status": "running",
        "service": "productivity module",
        "message": "Use /docs for API documentation"
    }
