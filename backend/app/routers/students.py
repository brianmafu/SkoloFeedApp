from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from ..database import get_db
from ..db_models import School, Student
from ..schemas import Page, StudentCreate, StudentRead
from ..security import require_admin

router = APIRouter(prefix="/students", tags=["students"])


@router.post("", response_model=StudentRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    school = db.get(School, payload.school_id)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    student = Student(**payload.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@router.get("", response_model=Page[StudentRead], dependencies=[Depends(require_admin)])
def list_students(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    total = db.scalar(select(func.count()).select_from(Student)) or 0
    items = db.scalars(select(Student).order_by(Student.created_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return Page(items=list(items), total=total, page=page, page_size=page_size)
