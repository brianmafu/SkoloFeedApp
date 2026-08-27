from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..database import get_db
from ..db_models import School
from ..schemas import Page, SchoolCreate, SchoolRead, SchoolUpdate
from ..security import require_admin

router = APIRouter(prefix="/schools", tags=["schools"])


@router.post("/onboard", response_model=SchoolRead, status_code=status.HTTP_201_CREATED)
def onboard_school(payload: SchoolCreate, db: Session = Depends(get_db)):
    if not payload.terms_accepted:
        raise HTTPException(status_code=422, detail="Terms must be accepted")
    school = School(**payload.model_dump(exclude={"terms_accepted"}))
    db.add(school)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="EMIS number already registered") from exc
    db.refresh(school)
    return school


@router.get("", response_model=Page[SchoolRead], dependencies=[Depends(require_admin)])
def list_schools(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    total = db.scalar(select(func.count()).select_from(School)) or 0
    items = db.scalars(select(School).order_by(School.created_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return Page(items=list(items), total=total, page=page, page_size=page_size)


@router.patch("/{school_id}", response_model=SchoolRead, dependencies=[Depends(require_admin)])
def update_school(school_id: str, payload: SchoolUpdate, db: Session = Depends(get_db)):
    school = db.get(School, school_id)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(school, key, value)
    db.commit(); db.refresh(school)
    return school

