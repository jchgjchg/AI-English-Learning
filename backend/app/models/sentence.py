from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database import Base


class Sentence(Base):

    __tablename__ = "sentences"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    lesson_id = Column(
        Integer,
        ForeignKey(
            "lessons.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )


    sentence_number = Column(
        Integer,
        nullable=True
    )


    type = Column(
        String(50),
        nullable=False
    )


    english = Column(
        Text,
        nullable=False
    )

    chinese = Column(
        Text,
        nullable=True
    )


    start_time = Column(
        Float,
        nullable=False
    )


    end_time = Column(
        Float,
        nullable=False
    )


    audio_url = Column(
        String(500),
        nullable=True
    )

    audio_path = Column(
        String(500),
        nullable=True
    )

    word_analysis = Column(
        Text,
        nullable=True
    )

    grammar_analysis = Column(
        Text,
        nullable=True
    )

    ai_explanation = Column(
        Text,
        nullable=True
    )

    example_sentences = Column(
        Text,
        nullable=True
    )


    lesson = relationship(
        "Lesson",
        back_populates="sentences"
    )
