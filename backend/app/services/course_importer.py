from sqlalchemy.orm import Session

from app.models.lesson import Lesson
from app.models.sentence import Sentence

from app.services.course_processor import transcribe_course_audio
from app.services.sentence_processor import clean_segments
from app.services.sentence_splitter import split_sentences
from app.services.sentence_quality_filter import filter_sentences


def import_course(
    db: Session,
    audio_path: str,
    book: int,
    lesson_number: int,
    title: str,
):
    """
    导入一节课程

    流程：
        1. Whisper识别
        2. 清洗Segment
        3. 分句
        4. 质量过滤
        5. 保存Lesson
        6. 保存Sentence（不裁剪音频，前端通过起止时间定位播放）
    """

    try:
        print("① Whisper...")
        whisper_result = transcribe_course_audio(audio_path)

        print("② Clean Segments...")
        cleaned_segments = clean_segments(whisper_result["segments"])

        print("③ Split Sentences...")
        sentences = split_sentences(cleaned_segments)

        print("④ Filter Sentences...")
        sentences = filter_sentences(sentences)

        print("⑤ Create Lesson...")
        lesson = Lesson(
            book=book,
            lesson_number=lesson_number,
            title=title,
            content=whisper_result["text"],
            audio_url=audio_path,
            audio_path=audio_path,
            status="completed",
        )
        db.add(lesson)
        db.flush()

        print("⑥ Save Sentences...")
        for item in sentences:
            sentence = Sentence(
                lesson_id=lesson.id,
                sentence_number=item.get("sentence_number"),
                type=item["type"],
                english=item["english"],
                start_time=item["start"],
                end_time=item["end"],
                # 不再裁剪音频文件，前端通过 start_time/end_time 定位播放
            )
            db.add(sentence)

        db.commit()
        db.refresh(lesson)

        print(f"✅ Import Success Lesson={lesson.id} Sentences={len(sentences)}")
        return lesson

    except Exception as e:
        db.rollback()
        print("❌ Import Failed")
        print(e)
        raise
