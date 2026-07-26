from pydantic import BaseModel


class LessonResponse(BaseModel):

    id: int
    book: int
    lesson_number: int
    title: str
    content: str | None = None
    audio_url: str | None = None

    class Config:
        from_attributes = True