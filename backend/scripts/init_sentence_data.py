from app.database import SessionLocal
from app.models.sentence import Sentence


db = SessionLocal()


sentences = [
    {
        "lesson_id": 1,
        "sentence_number": 1,
        "type": "sentence",
        "english": "Excuse me!",
        "chinese": "打扰一下！",
        "audio_url": "/media/audio/lesson001.mp3",
        "start_time": 0,
        "end_time": 1.2
    },
    {
        "lesson_id": 1,
        "sentence_number": 2,
        "type": "sentence",
        "english": "Yes?",
        "chinese": "是的？",
        "audio_url": "/media/audio/lesson001.mp3",
        "start_time": 1.2,
        "end_time": 2
    },
    {
        "lesson_id": 1,
        "sentence_number": 3,
        "type": "sentence",
        "english": "Is this your handbag?",
        "chinese": "这是你的手提包吗？",
        "audio_url": "/media/audio/lesson001.mp3",
        "start_time": 2,
        "end_time": 4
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
        for key, value in item.items():
            setattr(
                exists,
                key,
                value
            )

        print(
            f"Updated sentence {item['sentence_number']}"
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
