from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.models.lesson import Lesson
from app.models.sentence import Sentence

from app.schemas.sentence import SentenceResponse
from app.schemas.lesson import (
    LessonSummary,
    LessonResponse
)


router = APIRouter(
    prefix="/api/lessons",
    tags=["Lessons"]
)



# =========================
# 获取课程列表
# =========================

@router.get(
    "",
    response_model=List[LessonSummary]
)
def list_lessons(
    db: Session = Depends(get_db)
):

    lessons = (
        db.query(Lesson)
        .order_by(
            Lesson.book,
            Lesson.lesson_number
        )
        .all()
    )


    return lessons





# =========================
# 获取课程句子列表
# =========================

@router.get(
    "/{lesson_id}/sentences",
    response_model=List[SentenceResponse]
)
def get_lesson_sentences(
    lesson_id: int,
    db: Session = Depends(get_db)
):

    sentences = (
        db.query(Sentence)
        .filter(
            Sentence.lesson_id == lesson_id
        )
        .order_by(
            Sentence.sentence_number
        )
        .all()
    )


    # 处理音频地址

    for sentence in sentences:

        if sentence.audio_url:

            if not sentence.audio_url.startswith("/media"):

                sentence.audio_url = (
                    f"/media/audio/{sentence.audio_url}"
                )


    return sentences





# =========================
# 获取课程详情
# =========================

@router.get(
    "/{lesson_id}",
    response_model=LessonResponse
)
def get_lesson(
    lesson_id: int,
    db: Session = Depends(get_db)
):

    lesson = (
        db.query(Lesson)
        .filter(
            Lesson.id == lesson_id
        )
        .first()
    )


    if lesson is None:

        raise HTTPException(
            status_code=404,
            detail="Lesson not found"
        )


    # 处理课文音频地址

    if lesson.audio_url:

        if not lesson.audio_url.startswith("/media"):

            lesson.audio_url = (
                f"/media/audio/{lesson.audio_url}"
            )


    return lesson