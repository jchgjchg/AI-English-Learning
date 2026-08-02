from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class PronunciationRecord(Base):
    """发音练习记录"""

    __tablename__ = "pronunciation_records"

    id = Column(Integer, primary_key=True, index=True)

    sentence_id = Column(
        Integer,
        ForeignKey("sentences.id", ondelete="CASCADE"),
        nullable=False,
    )

    lesson_id = Column(
        Integer,
        ForeignKey("lessons.id", ondelete="CASCADE"),
        nullable=False,
    )

    # 学习者录音文件路径
    audio_path = Column(String(500), nullable=True)

    # Whisper 识别出的文本
    recognized_text = Column(Text, nullable=True)

    # 总体评分 (0-100)
    score = Column(Float, nullable=False, default=0)

    # Word Error Rate (0-1, 越低越好)
    wer = Column(Float, nullable=True)

    # 准确率 (0-1)
    accuracy = Column(Float, nullable=True)

    # AI 详细反馈
    feedback = Column(Text, nullable=True)

    # 错误单词列表 (JSON)
    errors = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    sentence = relationship("Sentence")
    lesson = relationship("Lesson")
