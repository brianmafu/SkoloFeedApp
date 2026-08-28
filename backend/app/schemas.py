from datetime import datetime
from typing import Generic, TypeVar
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from .db_models import PostAudienceType, PostStatus, SchoolStatus, UserRole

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


class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str | None = None
    school_id: str | None = None
    role: UserRole = UserRole.parent


class UserRead(UserBase):
    id: str
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ParentCreate(BaseModel):
    school_id: str
    first_name: str
    last_name: str
    email: EmailStr | None = None
    phone: str | None = None
    is_verified: bool = False


class ParentRead(ParentCreate):
    id: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class StudentCreate(BaseModel):
    school_id: str
    first_name: str
    last_name: str
    grade: str | None = None
    class_name: str | None = None


class StudentRead(StudentCreate):
    id: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ParentStudentLinkCreate(BaseModel):
    parent_id: str
    student_id: str
    relationship_type: str = "guardian"
    is_verified: bool = False


class PostCreate(BaseModel):
    school_id: str
    title: str = Field(min_length=3, max_length=160)
    body: str = Field(min_length=3, max_length=4000)
    category: str = Field(max_length=40)
    emoji: str = "📣"
    colour: str = "0xFF0789EC"
    audience: PostAudienceType = PostAudienceType.everyone
    comments_enabled: bool = True
    is_urgent: bool = False


class PostRead(PostCreate):
    id: str
    school_name: str
    status: PostStatus
    likes: int
    comments: int
    published_at: datetime | None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class PostLikeResponse(BaseModel):
    post_id: str
    likes: int
    liked: bool


class CommentCreate(BaseModel):
    post_id: str
    body: str = Field(min_length=1, max_length=2000)
    user_id: str | None = None


class CommentRead(CommentCreate):
    id: str
    is_approved: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class NotificationCreate(BaseModel):
    school_id: str
    user_id: str | None = None
    title: str = Field(min_length=1, max_length=160)
    message: str = Field(min_length=1, max_length=1000)


class NotificationRead(NotificationCreate):
    id: str
    is_read: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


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

