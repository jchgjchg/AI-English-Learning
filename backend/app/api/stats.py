"""
学习统计 API

提供：
  - 今日/累计学习统计
  - 每日练习趋势
  - 评分趋势
"""

from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func as sqlfunc

from app.dependencies import get_db
from app.models.pronunciation_record import PronunciationRecord
from app.models.learning_record import LearningRecord
from app.models.lesson import Lesson
from app.models.sentence import Sentence


router = APIRouter(
    prefix="/api/stats",
    tags=["Stats"],
)


@router.get("/summary")
def get_stats_summary(db: Session = Depends(get_db)):
    """获取学习统计汇总"""

    now = datetime.utcnow()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    week_start = today_start - timedelta(days=now.weekday())

    # ========== 发音练习统计 ==========

    # 总练习次数
    total_practices = db.query(PronunciationRecord).count()

    # 今日练习次数
    today_practices = (
        db.query(PronunciationRecord)
        .filter(PronunciationRecord.created_at >= today_start)
        .count()
    )

    # 平均分
    avg_score_row = db.query(
        sqlfunc.avg(PronunciationRecord.score)
    ).filter(
        PronunciationRecord.score > 0
    ).first()
    avg_score = round(avg_score_row[0], 1) if avg_score_row and avg_score_row[0] else 0

    # 最高分
    max_score_row = db.query(
        sqlfunc.max(PronunciationRecord.score)
    ).first()
    max_score = round(max_score_row[0], 1) if max_score_row and max_score_row[0] else 0

    # 今日平均分
    today_avg_row = (
        db.query(sqlfunc.avg(PronunciationRecord.score))
        .filter(
            PronunciationRecord.created_at >= today_start,
            PronunciationRecord.score > 0,
        )
        .first()
    )
    today_avg_score = round(today_avg_row[0], 1) if today_avg_row and today_avg_row[0] else 0

    # 练习的句子数量（去重）
    practiced_sentences = (
        db.query(PronunciationRecord.sentence_id)
        .distinct()
        .count()
    )

    # 练习过的课程数量（去重）
    practiced_lessons = (
        db.query(PronunciationRecord.lesson_id)
        .distinct()
        .count()
    )

    # ========== 学习时长统计 ==========

    # 累计学习时长（秒）
    total_duration_row = db.query(
        sqlfunc.sum(LearningRecord.duration)
    ).filter(
        LearningRecord.duration.isnot(None)
    ).first()
    total_duration = round(total_duration_row[0], 1) if total_duration_row and total_duration_row[0] else 0

    # 今日学习时长
    today_duration_row = (
        db.query(sqlfunc.sum(LearningRecord.duration))
        .filter(
            LearningRecord.created_at >= today_start,
            LearningRecord.duration.isnot(None),
        )
        .first()
    )
    today_duration = round(today_duration_row[0], 1) if today_duration_row and today_duration_row[0] else 0

    # 播放次数
    total_plays = (
        db.query(LearningRecord)
        .filter(
            LearningRecord.record_type.in_(["play_lesson", "play_sentence"])
        )
        .count()
    )

    today_plays = (
        db.query(LearningRecord)
        .filter(
            LearningRecord.record_type.in_(["play_lesson", "play_sentence"]),
            LearningRecord.created_at >= today_start,
        )
        .count()
    )

    # 已导入课程总数
    total_lessons = db.query(Lesson).count()

    return {
        "today": {
            "practices": today_practices,
            "avg_score": today_avg_score,
            "duration": today_duration,
            "plays": today_plays,
        },
        "cumulative": {
            "total_practices": total_practices,
            "avg_score": avg_score,
            "max_score": max_score,
            "total_duration": total_duration,
            "total_plays": total_plays,
            "practiced_sentences": practiced_sentences,
            "practiced_lessons": practiced_lessons,
            "total_lessons": total_lessons,
        },
    }


@router.get("/daily")
def get_daily_stats(
    days: int = 14,
    db: Session = Depends(get_db),
):
    """获取每日学习统计（最近 N 天）"""

    now = datetime.utcnow()
    start_date = now - timedelta(days=days - 1)

    daily = []

    for i in range(days):
        day_start = (start_date + timedelta(days=i)).replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        day_end = day_start + timedelta(days=1)

        # 每日练习次数
        practices = (
            db.query(PronunciationRecord)
            .filter(
                PronunciationRecord.created_at >= day_start,
                PronunciationRecord.created_at < day_end,
            )
            .count()
        )

        # 每日平均分
        avg_row = (
            db.query(sqlfunc.avg(PronunciationRecord.score))
            .filter(
                PronunciationRecord.created_at >= day_start,
                PronunciationRecord.created_at < day_end,
                PronunciationRecord.score > 0,
            )
            .first()
        )
        avg_score = round(avg_row[0], 1) if avg_row and avg_row[0] else 0

        # 每日学习时长
        dur_row = (
            db.query(sqlfunc.sum(LearningRecord.duration))
            .filter(
                LearningRecord.created_at >= day_start,
                LearningRecord.created_at < day_end,
                LearningRecord.duration.isnot(None),
            )
            .first()
        )
        duration = round(dur_row[0], 1) if dur_row and dur_row[0] else 0

        daily.append(
            {
                "date": day_start.strftime("%Y-%m-%d"),
                "practices": practices,
                "avg_score": avg_score,
                "duration": duration,
            }
        )

    return daily


@router.get("/recent-scores")
def get_recent_scores(
    limit: int = 20,
    db: Session = Depends(get_db),
):
    """获取最近评分记录"""

    records = (
        db.query(PronunciationRecord)
        .order_by(PronunciationRecord.created_at.desc())
        .limit(limit)
        .all()
    )

    result = []
    for r in records:
        sentence = (
            db.query(Sentence)
            .filter(Sentence.id == r.sentence_id)
            .first()
        )
        result.append(
            {
                "id": r.id,
                "score": r.score,
                "sentence_id": r.sentence_id,
                "sentence_text": sentence.english[:80] if sentence else "",
                "created_at": r.created_at.isoformat() if r.created_at else None,
            }
        )

    return result


@router.post("/record-play")
def record_play_event(
    lesson_id: int = None,
    sentence_id: int = None,
    duration: float = 0,
    db: Session = Depends(get_db),
):
    """记录一次播放事件"""

    record_type = "play_sentence" if sentence_id else "play_lesson"

    record = LearningRecord(
        lesson_id=lesson_id,
        sentence_id=sentence_id,
        record_type=record_type,
        duration=duration,
    )
    db.add(record)
    db.commit()

    return {"success": True}
