from pathlib import Path
from uuid import uuid4

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException,
    Depends,
)
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.sentence import Sentence
from app.models.lesson import Lesson
from app.models.pronunciation_record import PronunciationRecord
from app.services.whisper_service import transcribe_audio
from app.services.pronunciation_scorer import score_pronunciation


router = APIRouter(
    prefix="/api/pronunciation",
    tags=["Pronunciation"],
)


UPLOAD_DIR = Path("uploads") / "pronunciation"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def upload_audio(audio: UploadFile = File(...)):

    if audio.content_type is None:
        raise HTTPException(status_code=400, detail="Invalid audio")

    suffix = Path(audio.filename or "audio.mp3").suffix
    filename = f"{uuid4()}{suffix}"
    save_path = UPLOAD_DIR / filename

    content = await audio.read()
    save_path.write_bytes(content)

    result = transcribe_audio(str(save_path))

    return {
        "success": True,
        "filename": filename,
        "path": str(save_path),
        "text": result["text"],
    }


# =========================
# 发音评分
# =========================

@router.post("/score")
async def score_learner_pronunciation(
    sentence_id: int = Form(...),
    audio: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    对学习者的跟读发音进行评分

    评分方法：MFCC + DTW 波形相似度比较
    """

    # 1. 获取原句和课程信息
    sentence = (
        db.query(Sentence)
        .filter(Sentence.id == sentence_id)
        .first()
    )

    if sentence is None:
        raise HTTPException(
            status_code=404,
            detail="Sentence not found",
        )

    lesson = (
        db.query(Lesson)
        .filter(Lesson.id == sentence.lesson_id)
        .first()
    )

    if lesson is None:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found",
        )

    # 2. 保存学习者录音
    suffix = Path(audio.filename or "audio.webm").suffix
    filename = f"{uuid4()}{suffix}"
    save_path = UPLOAD_DIR / filename

    content = await audio.read()
    save_path.write_bytes(content)

    # 3. 评分
    try:
        result = score_pronunciation(
            reference=sentence.english,
            learner_audio_path=str(save_path),
            original_audio_path=lesson.audio_path,
            start_time=sentence.start_time or 0,
            end_time=sentence.end_time or 0,
        )
    except Exception as e:
        save_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=500,
            detail=f"Pronunciation scoring failed: {str(e)}",
        )

    # 4. 保存记录到数据库
    record = PronunciationRecord(
        sentence_id=sentence.id,
        lesson_id=sentence.lesson_id,
        audio_path=str(save_path),
        recognized_text=result["recognized_text"],
        score=result["score"],
        wer=0,
        accuracy=result["accuracy"],
        feedback=result["feedback"],
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "success": True,
        "record_id": record.id,
        "sentence_id": sentence.id,
        "english": sentence.english,
        "recognized_text": result["recognized_text"],
        "score": result["score"],
        "audio_similarity": result["audio_similarity"],
        "accuracy": result["accuracy"],
        "errors": result["errors"],
        "feedback": result["feedback"],
        "learner_audio_url": f"/uploads/pronunciation/{filename}",
        "lesson_audio_url": f"/{lesson.audio_path}" if lesson.audio_path and not lesson.audio_path.startswith("/") else lesson.audio_path,
        "sentence_start_time": sentence.start_time,
        "sentence_end_time": sentence.end_time,
    }


# =========================
# 获取历史评分记录
# =========================

@router.get("/records/{sentence_id}")
def get_pronunciation_records(
    sentence_id: int,
    db: Session = Depends(get_db),
):
    """获取某个句子的所有发音练习记录"""

    records = (
        db.query(PronunciationRecord)
        .filter(PronunciationRecord.sentence_id == sentence_id)
        .order_by(PronunciationRecord.created_at.desc())
        .limit(20)
        .all()
    )

    return [
        {
            "id": r.id,
            "score": r.score,
            "accuracy": r.accuracy,
            "recognized_text": r.recognized_text,
            "feedback": r.feedback,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in records
    ]
