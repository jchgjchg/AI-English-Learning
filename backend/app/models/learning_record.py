from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    DateTime,
    ForeignKey,
)
from sqlalchemy.sql import func
from app.database import Base


class LearningRecord(Base):
    """学习记录：跟踪播放、练习等行为"""

    __tablename__ = "learning_records"

    id = Column(Integer, primary_key=True, index=True)

    lesson_id = Column(
        Integer,
        ForeignKey("lessons.id", ondelete="CASCADE"),
        nullable=True,
    )

    # 记录类型: play_lesson, play_sentence, practice
    record_type = Column(String(30), nullable=False, index=True)

    # 时长（秒）
    duration = Column(Float, nullable=True, default=0)

    # 关联的句子 ID（如果是句子级别的操作）
    sentence_id = Column(
        Integer,
        ForeignKey("sentences.id", ondelete="SET NULL"),
        nullable=True,
    )

    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
