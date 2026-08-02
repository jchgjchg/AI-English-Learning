from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Lesson(Base):

    __tablename__ = "lessons"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    # 第几册
    book = Column(
        Integer,
        nullable=False
    )


    # 第几课
    lesson_number = Column(
        Integer,
        nullable=False
    )


    # 标题
    title = Column(
        String(200),
        nullable=False
    )


    # Whisper 原始全文
    content = Column(
        Text,
        nullable=True
    )


    # 中文翻译
    translation = Column(
        Text,
        nullable=True
    )


    # 语法笔记
    grammar_note = Column(
        Text,
        nullable=True
    )


    # AI生成讲解
    ai_explanation = Column(
        Text,
        nullable=True
    )


    # 音频文件路径
    audio_url = Column(
        String(500),
        nullable=True
    )

    audio_path = Column(
        String(500),
        nullable=True
    )


    # 状态
    # uploaded
    # processing
    # completed
    # failed
    status = Column(
        String(30),
        default="uploaded",
        nullable=False
    )


    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


    # 一课对应多个句子
    sentences = relationship(
        "Sentence",
        back_populates="lesson",
        cascade="all, delete-orphan",
        order_by="Sentence.sentence_number"
    )
