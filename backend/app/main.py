from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.database import engine, Base
from app.models import Lesson
from app.api.lessons import router as lesson_router


app = FastAPI(
    title="AI-English-Learning API",
    version="0.1.0"
)

app.mount(
    "/media",
    StaticFiles(directory="media"),
    name="media"
)

# 创建数据库表
Base.metadata.create_all(bind=engine)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://192.168.123.89:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 注册 API 路由
app.include_router(
    lesson_router
)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "project": "AI-English-Learning",
        "version": "0.1.0"
    }