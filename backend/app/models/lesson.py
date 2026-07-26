from sqlalchemy import Column, Integer, String, Text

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

    audio_url = Column(
        String(500),
        nullable=True
    )