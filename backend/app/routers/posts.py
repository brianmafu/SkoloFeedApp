from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload
from ..database import get_db
from ..db_models import Post, PostStatus, School
from ..schemas import ModerationRequest, Page, PostCreate, PostLikeResponse, PostRead
from ..security import require_admin

router = APIRouter(prefix="/posts", tags=["posts"])


def present(post: Post) -> PostRead:
    return PostRead.model_validate({**{c.name: getattr(post, c.name) for c in post.__table__.columns}, "school_name": post.school.name})


@router.get("", response_model=Page[PostRead])
def list_posts(status_filter: PostStatus | None = Query(None, alias="status"), school_id: str | None = Query(None, alias="school_id"), page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    query = select(Post).options(joinedload(Post.school))
    count_query = select(func.count()).select_from(Post)
    if status_filter:
        query = query.where(Post.status == status_filter)
        count_query = count_query.where(Post.status == status_filter)
    if school_id:
        query = query.where(Post.school_id == school_id)
        count_query = count_query.where(Post.school_id == school_id)
    items = db.scalars(query.order_by(Post.created_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return Page(items=[present(item) for item in items], total=db.scalar(count_query) or 0, page=page, page_size=page_size)


@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_post(payload: PostCreate, db: Session = Depends(get_db)):
    school = db.get(School, payload.school_id)
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    post = Post(**payload.model_dump(), school=school)
    db.add(post); db.commit(); db.refresh(post)
    return present(post)


@router.post("/{post_id}/like", response_model=PostLikeResponse)
def like_post(post_id: str, db: Session = Depends(get_db)):
    post = db.scalar(select(Post).where(Post.id == post_id))
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    post.likes += 1
    db.commit(); db.refresh(post)
    return PostLikeResponse(post_id=post.id, likes=post.likes, liked=True)


@router.delete("/{post_id}/like", response_model=PostLikeResponse)
def unlike_post(post_id: str, db: Session = Depends(get_db)):
    post = db.scalar(select(Post).where(Post.id == post_id))
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    post.likes = max(0, post.likes - 1)
    db.commit(); db.refresh(post)
    return PostLikeResponse(post_id=post.id, likes=post.likes, liked=False)


@router.patch("/{post_id}/moderate", response_model=PostRead, dependencies=[Depends(require_admin)])
def moderate_post(post_id: str, payload: ModerationRequest, db: Session = Depends(get_db)):
    post = db.scalar(select(Post).options(joinedload(Post.school)).where(Post.id == post_id))
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if payload.status not in (PostStatus.published, PostStatus.rejected):
        raise HTTPException(status_code=422, detail="Moderation status must be published or rejected")
    post.status = payload.status
    post.published_at = datetime.now(timezone.utc) if payload.status == PostStatus.published else None
    db.commit(); db.refresh(post)
    return present(post)

