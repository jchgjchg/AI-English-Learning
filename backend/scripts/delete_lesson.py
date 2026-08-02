from app.database import SessionLocal
from app.models.lesson import Lesson
from app.models.sentence import Sentence


db = SessionLocal()


lesson = (

    db.query(Lesson)

    .filter(

        Lesson.book == 1,

        Lesson.lesson_number == 1

    )

    .first()

)


if lesson:


    db.query(Sentence).filter(

        Sentence.lesson_id == lesson.id

    ).delete()


    db.delete(lesson)


    db.commit()


    print(
        "deleted lesson 1"
    )


else:

    print(
        "lesson not found"
    )


db.close()