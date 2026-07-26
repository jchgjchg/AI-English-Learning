from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Lesson(Base):

    __tablename__ = "lessons"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    book = Column(
        Integer,
        nullable=False
    )


    lesson_number = Column(
        Integer,
        nullable=False
    )


    title = Column(
        String(200),
        nullable=False
    )


    content = Column(
        Text,
        nullable=True
    )


    translation = Column(
        Text,
        nullable=True
    )


    grammar_note = Column(
        Text,
        nullable=True
    )


    ai_explanation = Column(
        Text,
        nullable=True
    )


    audio_url = Column(
        String(500),
        nullable=True
    )


    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )