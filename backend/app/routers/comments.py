from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from ..database import get_db
from ..db_models import Comment, Post
from ..schemas import CommentCreate, CommentRead, Page
from ..security import require_admin

router = APIRouter(prefix="/comments", tags=["comments"])


@router.post("", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
def create_comment(payload: CommentCreate, db: Session = Depends(get_db)):
    post = db.get(Post, payload.post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    comment = Comment(**payload.model_dump())
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@router.get("", response_model=Page[CommentRead], dependencies=[Depends(require_admin)])
def list_comments(post_id: str | None = None, page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    query = select(Comment)
    if post_id:
        query = query.where(Comment.post_id == post_id)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = db.scalars(query.order_by(Comment.created_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return Page(items=list(items), total=total, page=page, page_size=page_size)
