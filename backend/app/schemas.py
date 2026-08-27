from datetime import datetime
from typing import Generic, TypeVar
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from .db_models import PostStatus, SchoolStatus

T = TypeVar("T")


class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    page_size: int


class SchoolBase(BaseModel):
    name: str = Field(min_length=2, max_length=140)
    emis_number: str = Field(min_length=4, max_length=20)
    province: str
    city: str
    contact_email: EmailStr
    contact_phone: str
    principal_name: str
    learner_count: int = Field(default=0, ge=0)


class SchoolCreate(SchoolBase):
    terms_accepted: bool


class SchoolUpdate(BaseModel):
    name: str | None = None
    contact_email: EmailStr | None = None
    contact_phone: str | None = None
    principal_name: str | None = None
    learner_count: int | None = Field(default=None, ge=0)
    status: SchoolStatus | None = None


class SchoolRead(SchoolBase):
    id: str
    status: SchoolStatus
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class PostCreate(BaseModel):
    school_id: str
    title: str = Field(min_length=3, max_length=160)
    body: str = Field(min_length=3, max_length=4000)
    category: str = Field(max_length=40)
    emoji: str = "📣"
    colour: str = "0xFF0789EC"
    is_urgent: bool = False


class PostRead(PostCreate):
    id: str
    school_name: str
    status: PostStatus
    likes: int
    comments: int
    published_at: datetime | None
    created_at: datetime


class ModerationRequest(BaseModel):
    status: PostStatus
    reason: str | None = Field(default=None, max_length=500)


class DashboardStats(BaseModel):
    schools: int
    active_schools: int
    posts: int
    pending_posts: int
    published_posts: int
    total_reactions: int

