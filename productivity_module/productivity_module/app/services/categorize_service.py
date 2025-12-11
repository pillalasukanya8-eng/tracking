# app/services/categorize_service.py
from sqlalchemy.orm import Session
from app.models.app_category import AppCategory

def get_category(db: Session, app_name: str = None, website: str = None) -> str:
    """
    Return 'productive' | 'unproductive' | 'neutral' based on app_name or website domain.
    Priority: exact app_name match -> domain match -> neutral
    """
    if app_name:
        c = db.query(AppCategory).filter(AppCategory.name.ilike(app_name)).first()
        if c:
            return c.type

    if website:
        # normalize domain (strip protocol and path)
        domain = website.strip().lower()
        for prefix in ("http://", "https://"):
            if domain.startswith(prefix):
                domain = domain[len(prefix):]
        domain = domain.split("/")[0]
        c = db.query(AppCategory).filter(AppCategory.name.ilike(domain)).first()
        if c:
            return c.type

    return "neutral"
