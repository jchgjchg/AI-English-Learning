from pydantic import BaseModel


class SentenceResponse(BaseModel):

    id: int

    lesson_id: int

    sentence_number: int

    english: str

    chinese: str | None = None

    audio_url: str | None = None


    # AI fields

    word_analysis: str | None = None

    grammar_analysis: str | None = None

    ai_explanation: str | None = None

    example_sentences: str | None = None


    class Config:

        from_attributes = True
