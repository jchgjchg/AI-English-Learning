from app.database import SessionLocal
from app.models.lesson import Lesson


db = SessionLocal()


lesson = Lesson(
    book=1,
    lesson_number=1,
    title="Excuse me!",
    content="Excuse me! Yes? Is this your handbag?",
    audio_url="lesson001.mp3"
)


db.add(lesson)
db.commit()


db.close()

print("Lesson created")