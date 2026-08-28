import enum
import uuid
from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base


class SchoolStatus(str, enum.Enum):
    pending = "pending"
    active = "active"
    suspended = "suspended"


class PostStatus(str, enum.Enum):
    draft = "draft"
    pending = "pending"
    published = "published"
    rejected = "rejected"


class UserRole(str, enum.Enum):
    super_admin = "SUPER_ADMIN"
    school_admin = "SCHOOL_ADMIN"
    parent = "PARENT"
    student = "STUDENT"


class PostAudienceType(str, enum.Enum):
    everyone = "everyone"
    parents = "parents"
    students = "students"
    grades = "grades"
    classes = "classes"
    selected = "selected"


class School(Base):
    __tablename__ = "schools"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(140), index=True)
    emis_number: Mapped[str] = mapped_column(String(20), unique=True, index=True)
    province: Mapped[str] = mapped_column(String(40))
    city: Mapped[str] = mapped_column(String(80))
    contact_email: Mapped[str] = mapped_column(String(200))
    contact_phone: Mapped[str] = mapped_column(String(30))
    principal_name: Mapped[str] = mapped_column(String(120))
    learner_count: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[SchoolStatus] = mapped_column(Enum(SchoolStatus), default=SchoolStatus.pending)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    posts: Mapped[list["Post"]] = relationship(back_populates="school", cascade="all, delete-orphan")
    users: Mapped[list["User"]] = relationship(back_populates="school", cascade="all, delete-orphan")
    students: Mapped[list["Student"]] = relationship(back_populates="school", cascade="all, delete-orphan")
    parents: Mapped[list["Parent"]] = relationship(back_populates="school", cascade="all, delete-orphan")
    notifications: Mapped[list["Notification"]] = relationship(back_populates="school", cascade="all, delete-orphan")


class User(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    school_id: Mapped[str | None] = mapped_column(ForeignKey("schools.id"), nullable=True, index=True)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.parent, index=True)
    first_name: Mapped[str] = mapped_column(String(80))
    last_name: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    phone: Mapped[str | None] = mapped_column(String(30), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    school: Mapped[School | None] = relationship(back_populates="users")
    comments: Mapped[list["Comment"]] = relationship(back_populates="author", cascade="all, delete-orphan")
    notifications: Mapped[list["Notification"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class Student(Base):
    __tablename__ = "students"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    school_id: Mapped[str] = mapped_column(ForeignKey("schools.id"), index=True)
    first_name: Mapped[str] = mapped_column(String(80))
    last_name: Mapped[str] = mapped_column(String(80))
    grade: Mapped[str | None] = mapped_column(String(60), nullable=True)
    class_name: Mapped[str | None] = mapped_column(String(80), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    school: Mapped[School] = relationship(back_populates="students")
    parent_links: Mapped[list["ParentStudentRelationship"]] = relationship(back_populates="student", cascade="all, delete-orphan")


class Parent(Base):
    __tablename__ = "parents"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    school_id: Mapped[str] = mapped_column(ForeignKey("schools.id"), index=True)
    first_name: Mapped[str] = mapped_column(String(80))
    last_name: Mapped[str] = mapped_column(String(80))
    email: Mapped[str | None] = mapped_column(String(200), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(30), nullable=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    school: Mapped[School] = relationship(back_populates="parents")
    student_links: Mapped[list["ParentStudentRelationship"]] = relationship(back_populates="parent", cascade="all, delete-orphan")


class ParentStudentRelationship(Base):
    __tablename__ = "parent_students"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    parent_id: Mapped[str] = mapped_column(ForeignKey("parents.id"), index=True)
    student_id: Mapped[str] = mapped_column(ForeignKey("students.id"), index=True)
    relationship_type: Mapped[str] = mapped_column(String(40), default="guardian")
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    parent: Mapped[Parent] = relationship(back_populates="student_links")
    student: Mapped[Student] = relationship(back_populates="parent_links")


class Post(Base):
    __tablename__ = "posts"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    school_id: Mapped[str] = mapped_column(ForeignKey("schools.id"), index=True)
    title: Mapped[str] = mapped_column(String(160))
    body: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(40), index=True)
    emoji: Mapped[str] = mapped_column(String(12), default="📣")
    colour: Mapped[str] = mapped_column(String(12), default="0xFF0789EC")
    audience: Mapped[PostAudienceType] = mapped_column(Enum(PostAudienceType), default=PostAudienceType.everyone, index=True)
    comments_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    status: Mapped[PostStatus] = mapped_column(Enum(PostStatus), default=PostStatus.pending, index=True)
    is_urgent: Mapped[bool] = mapped_column(Boolean, default=False)
    likes: Mapped[int] = mapped_column(Integer, default=0)
    comments: Mapped[int] = mapped_column(Integer, default=0)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    school: Mapped[School] = relationship(back_populates="posts")
    comments_list: Mapped[list["Comment"]] = relationship(back_populates="post", cascade="all, delete-orphan")


class Comment(Base):
    __tablename__ = "comments"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    post_id: Mapped[str] = mapped_column(ForeignKey("posts.id"), index=True)
    user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True, index=True)
    body: Mapped[str] = mapped_column(Text)
    is_approved: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    post: Mapped[Post] = relationship(back_populates="comments_list")
    author: Mapped[User | None] = relationship(back_populates="comments")


class Notification(Base):
    __tablename__ = "notifications"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    school_id: Mapped[str] = mapped_column(ForeignKey("schools.id"), index=True)
    user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True, index=True)
    title: Mapped[str] = mapped_column(String(160))
    message: Mapped[str] = mapped_column(Text)
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    school: Mapped[School] = relationship(back_populates="notifications")
    user: Mapped[User | None] = relationship(back_populates="notifications")

