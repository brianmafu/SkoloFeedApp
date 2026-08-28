from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from ..database import get_db
from ..db_models import Parent, ParentStudentRelationship, School, Student
from ..schemas import Page, ParentCreate, ParentRead, ParentStudentLinkCreate
from ..security import require_admin

router = APIRouter(prefix="/parents", tags=["parents"])


@router.post("", response_model=ParentRead, status_code=status.HTTP_201_CREATED)
def create_parent(payload: ParentCreate, db: Session = Depends(get_db)):
    school = db.get(School, payload.school_id)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    parent = Parent(**payload.model_dump())
    db.add(parent)
    db.commit()
    db.refresh(parent)
    return parent


@router.get("", response_model=Page[ParentRead], dependencies=[Depends(require_admin)])
def list_parents(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    total = db.scalar(select(func.count()).select_from(Parent)) or 0
    items = db.scalars(select(Parent).order_by(Parent.created_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return Page(items=list(items), total=total, page=page, page_size=page_size)


@router.post("/link-student", response_model=ParentStudentLinkCreate, dependencies=[Depends(require_admin)])
def link_parent_to_student(payload: ParentStudentLinkCreate, db: Session = Depends(get_db)):
    parent = db.get(Parent, payload.parent_id)
    student = db.get(Student, payload.student_id)
    if not parent:
        raise HTTPException(status_code=404, detail="Parent not found")
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    # check existing mapping
    exists = db.scalar(select(ParentStudentRelationship).where(ParentStudentRelationship.parent_id == payload.parent_id, ParentStudentRelationship.student_id == payload.student_id))
    if exists:
        raise HTTPException(status_code=409, detail="Student mapping already exists")
    link = ParentStudentRelationship(**payload.model_dump())
    db.add(link)
    db.commit()
    db.refresh(link)
    return link
