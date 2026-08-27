from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from ..database import get_db
from ..db_models import Post, PostStatus, School, SchoolStatus
from ..schemas import DashboardStats
from ..security import require_admin

router = APIRouter(prefix="/dashboard", tags=["dashboard"], dependencies=[Depends(require_admin)])


@router.get("/stats", response_model=DashboardStats)
def dashboard_stats(db: Session = Depends(get_db)):
    count = lambda model, *criteria: db.scalar(select(func.count()).select_from(model).where(*criteria)) or 0
    return DashboardStats(
        schools=count(School), active_schools=count(School, School.status == SchoolStatus.active),
        posts=count(Post), pending_posts=count(Post, Post.status == PostStatus.pending),
        published_posts=count(Post, Post.status == PostStatus.published),
        total_reactions=db.scalar(select(func.coalesce(func.sum(Post.likes + Post.comments), 0))) or 0,
    )

