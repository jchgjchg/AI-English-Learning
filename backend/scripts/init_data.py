from app.database import SessionLocal
from app.models.lesson import Lesson


db = SessionLocal()


lesson = (
    db.query(Lesson)
    .filter(
        Lesson.book == 1,
        Lesson.lesson_number == 1
    )
    .first()
)

if lesson is None:
    lesson = Lesson(
        book=1,
        lesson_number=1,
        title="Excuse me!",
        content="Excuse me! Yes? Is this your handbag?",
        audio_url="lesson001.mp3",
        status="completed"
    )

    db.add(lesson)
else:
    lesson.title = "Excuse me!"
    lesson.content = "Excuse me! Yes? Is this your handbag?"
    lesson.audio_url = "lesson001.mp3"
    lesson.status = "completed"

db.commit()


db.close()

print("Lesson initialized")
