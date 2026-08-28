from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from ..database import get_db
from ..db_models import Notification, School
from ..schemas import NotificationCreate, NotificationRead, Page
from ..security import require_admin

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.post("", response_model=NotificationRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_notification(payload: NotificationCreate, db: Session = Depends(get_db)):
    school = db.get(School, payload.school_id)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    notification = Notification(**payload.model_dump())
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return notification


@router.get("", response_model=Page[NotificationRead], dependencies=[Depends(require_admin)])
def list_notifications(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    total = db.scalar(select(func.count()).select_from(Notification)) or 0
    items = db.scalars(select(Notification).order_by(Notification.created_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return Page(items=list(items), total=total, page=page, page_size=page_size)
