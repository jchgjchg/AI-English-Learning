from app.database import engine, Base
from app.models.sentence import Sentence


print("Creating lesson_sentences table...")

Base.metadata.create_all(bind=engine)

print("Done")