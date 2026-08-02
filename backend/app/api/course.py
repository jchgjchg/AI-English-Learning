from pathlib import Path

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Body,
)

from sqlalchemy.orm import Session

from app.database import SessionLocal

from app.models.lesson import Lesson

from app.services.course_importer import (
    import_course,
)

from app.services.file_parser import (
    parse_filename,
)

router = APIRouter(
    prefix="/api/course",
    tags=["Course"],
)

# ==========================
# 上传目录
# ==========================

UPLOAD_DIR = Path("uploads/courses")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

SUPPORTED_AUDIO = {".mp3", ".wav", ".m4a"}


# ==========================
# Upload
# ==========================

@router.post("/upload")
async def upload_course_audio(audio: UploadFile = File(...)):

    if not audio.content_type:
        raise HTTPException(status_code=400, detail="Invalid file")

    if not audio.content_type.startswith("audio"):
        raise HTTPException(status_code=400, detail="Only audio files allowed")

    filename = Path(audio.filename).name
    suffix = Path(filename).suffix.lower()

    if suffix not in SUPPORTED_AUDIO:
        raise HTTPException(status_code=400, detail="Unsupported audio format")

    save_path = UPLOAD_DIR / filename

    if save_path.exists():
        stem = save_path.stem
        index = 1
        while True:
            new_name = f"{stem}({index}){suffix}"
            new_path = UPLOAD_DIR / new_name
            if not new_path.exists():
                filename = new_name
                save_path = new_path
                break
            index += 1

    content = await audio.read()
    save_path.write_bytes(content)

    return {
        "success": True,
        "filename": filename,
        "original_name": audio.filename,
        "path": save_path.as_posix(),
    }


# ==========================
# Import One
# ==========================

@router.post("/import")
def import_one_course(
    path: str = Body(..., embed=True)
):
    db: Session = SessionLocal()

    try:
        info = parse_filename(Path(path).name)

        lesson = import_course(
            db=db,
            audio_path=path,
            book=info["book"],
            lesson_number=info["lesson_number"],
            title=info["title"],
        )

        return {
            "success": True,
            "lesson_id": lesson.id,
            "book": lesson.book,
            "lesson": lesson.lesson_number,
            "title": lesson.title,
        }
    finally:
        db.close()


# ==========================
# Import Folder (批量导入)
# ==========================

@router.post("/import-folder")
def import_folder():
    db: Session = SessionLocal()
    imported = []
    skipped = []
    failed = []

    try:
        files = sorted(
            [
                file
                for file in UPLOAD_DIR.iterdir()
                if file.suffix.lower() in SUPPORTED_AUDIO
            ]
        )

        for file in files:
            try:
                info = parse_filename(file.name)

                # 检查是否已导入
                exists = (
                    db.query(Lesson)
                    .filter(
                        Lesson.book == info["book"],
                        Lesson.lesson_number == info["lesson_number"],
                    )
                    .first()
                )

                if exists:
                    skipped.append(
                        {
                            "lesson": exists.lesson_number,
                            "title": exists.title,
                            "reason": "already_exists",
                        }
                    )
                    continue

                lesson = import_course(
                    db=db,
                    audio_path=str(file),
                    book=info["book"],
                    lesson_number=info["lesson_number"],
                    title=info["title"],
                )

                imported.append(
                    {
                        "lesson": lesson.lesson_number,
                        "title": lesson.title,
                    }
                )

            except Exception as e:
                failed.append(
                    {
                        "file": file.name,
                        "error": str(e),
                    }
                )

        return {
            "success": True,
            "total": len(files),
            "imported_count": len(imported),
            "skipped_count": len(skipped),
            "failed_count": len(failed),
            "imported": imported,
            "skipped": skipped,
            "failed": failed,
        }

    finally:
        db.close()
