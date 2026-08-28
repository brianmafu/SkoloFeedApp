from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from ..database import get_db
from ..db_models import Parent
from ..schemas import ParentRead

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=ParentRead)
def login_parent(payload: dict, db: Session = Depends(get_db)):
    email = payload.get("email", "").strip().lower()
    if not email:
        raise HTTPException(status_code=422, detail="Email required")
    parent = db.scalar(select(Parent).where(Parent.email == email)) if hasattr(db, 'scalar') else db.query(Parent).filter(Parent.email == email).first()
    if not parent:
        raise HTTPException(status_code=404, detail="Parent not found")
    return parent
