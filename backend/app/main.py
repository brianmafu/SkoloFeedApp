from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import get_settings
from .database import Base, SessionLocal, engine
from .db_models import Post, PostStatus, School, SchoolStatus
from .routers import dashboard, posts, schools


def seed_demo_data() -> None:
    db = SessionLocal()
    try:
        if db.query(School).count():
            return
        school = School(name="Lakeview Primary", emis_number="700400100", province="Gauteng", city="Johannesburg", contact_email="office@lakeview.example", contact_phone="+27 11 555 0100", principal_name="Mrs N. Mokoena", learner_count=684, status=SchoolStatus.active)
        db.add(school); db.flush()
        db.add_all([
            Post(school_id=school.id, title="Grade 5 Science Fair 🧪", body="Amazing volcano experiments! Well done to every young scientist.", category="Educational", emoji="🔬", status=PostStatus.published, likes=124, comments=12),
            Post(school_id=school.id, title="Soccer team win! ⚽", body="U11s take the win. Next fixture is Friday at 14:30.", category="Sport", emoji="🏆", colour="0xFF7654D8", status=PostStatus.published, likes=89, comments=8),
            Post(school_id=school.id, title="Parent meeting reminder", body="Join us in the school hall on Thursday at 17:30.", category="Parent meetings", emoji="👨‍👩‍👧", colour="0xFFF39B24", status=PostStatus.pending, is_urgent=True),
        ])
        db.commit()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(engine)
    seed_demo_data()
    yield


settings = get_settings()
app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan, docs_url="/docs")
app.add_middleware(CORSMiddleware, allow_origins=settings.origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(schools.router, prefix="/api/v1")
app.include_router(posts.router, prefix="/api/v1")
app.include_router(dashboard.router, prefix="/api/v1")


@app.get("/health", tags=["operations"])
def health():
    return {"status": "ok", "service": "skolofeed-api"}

