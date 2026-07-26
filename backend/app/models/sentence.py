from sqlalchemy import Column, Integer, String, Text

from app.database import Base


class Sentence(Base):

    __tablename__ = "lesson_sentences"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    lesson_id = Column(
        Integer,
        nullable=False
    )


    sentence_number = Column(
        Integer,
        nullable=False
    )


    english = Column(
        String(500),
        nullable=False
    )


    chinese = Column(
        Text,
        nullable=True
    )


    audio_url = Column(
        String(500),
        nullable=True
    )


    # AI 单句分析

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