from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.database import engine, Base, ensure_schema
from app.models import Lesson, PronunciationRecord, LearningRecord
from app.api.lessons import router as lesson_router
from app.api.pronunciation import (
    router as pronunciation_router
)
from app.api.course import router as course_router
from app.api.stats import router as stats_router


BACKEND_DIR = Path(__file__).resolve().parent.parent
MEDIA_DIR = BACKEND_DIR / "media"
UPLOADS_DIR = BACKEND_DIR / "uploads"


app = FastAPI(
    title="AI-English-Learning API",
    version="0.1.0"
)

app.mount(
    "/media",
    StaticFiles(directory=MEDIA_DIR),
    name="media"
)

app.mount(
    "/uploads",
    StaticFiles(directory=UPLOADS_DIR),
    name="uploads"
)

# 创建数据库表
Base.metadata.create_all(bind=engine)
ensure_schema()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://192.168.123.89:5173",
        "https://localhost:5173",
        "https://127.0.0.1:5173",
        "https://192.168.123.89:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 注册 API 路由
app.include_router(lesson_router)
app.include_router(pronunciation_router)
app.include_router(course_router)
app.include_router(stats_router)

@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "project": "AI-English-Learning",
        "version": "0.1.0"
    }
