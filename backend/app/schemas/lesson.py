from pydantic import BaseModel
from datetime import datetime


class LessonSummary(BaseModel):
    id: int
    book: int
    lesson_number: int
    title: str

    model_config = {
        "from_attributes": True
    }


class LessonResponse(BaseModel):
    id: int
    book: int
    lesson_number: int
    title: str

    content: str | None = None
    translation: str | None = None

    grammar_note: str | None = None
    ai_explanation: str | None = None

    audio_url: str | None = None

    created_at: datetime | None = None

    model_config = {
        "from_attributes": True
    }