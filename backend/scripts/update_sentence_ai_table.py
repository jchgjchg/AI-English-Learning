from app.database import engine


columns = [
    "word_analysis",
    "grammar_analysis",
    "ai_explanation",
    "example_sentences"
]


with engine.connect() as conn:

    for column in columns:

        try:

            conn.exec_driver_sql(
                f"""
                ALTER TABLE lesson_sentences
                ADD COLUMN {column} TEXT
                """
            )

            print(
                f"Added {column}"
            )


        except Exception as e:

            print(
                f"{column} exists"
            )


print(
    "Sentence AI fields upgrade complete"
)