from app.database import SessionLocal
from app.models.sentence import Sentence


db = SessionLocal()


sentences = [
    {
        "lesson_id": 1,
        "sentence_number": 1,
        "english": "Excuse me!",
        "chinese": "打扰一下！",
        "audio_url": "/media/audio/lesson001_01.mp3"
    },
    {
        "lesson_id": 1,
        "sentence_number": 2,
        "english": "Yes?",
        "chinese": "是的？",
        "audio_url": "/media/audio/lesson001_02.mp3"
    },
    {
        "lesson_id": 1,
        "sentence_number": 3,
        "english": "Is this your handbag?",
        "chinese": "这是你的手提包吗？",
        "audio_url": "/media/audio/lesson001_03.mp3"
    }
]


for item in sentences:

    exists = (
        db.query(Sentence)
        .filter(
            Sentence.lesson_id == item["lesson_id"],
            Sentence.sentence_number == item["sentence_number"]
        )
        .first()
    )


    if exists:
        print(
            f"Sentence {item['sentence_number']} exists"
        )
        continue


    sentence = Sentence(**item)

    db.add(sentence)

    print(
        f"Added sentence {item['sentence_number']}"
    )


db.commit()

db.close()

print("Sentence data initialized")