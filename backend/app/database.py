from pathlib import Path

from sqlalchemy import text
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


BACKEND_DIR = Path(__file__).resolve().parent.parent
DATABASE_URL = f"sqlite:///{BACKEND_DIR / 'nce.db'}"


engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    }
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base()


def ensure_schema():
    required_columns = {
        "lessons": {
            "audio_url": "VARCHAR(500)",
            "audio_path": "VARCHAR(500)",
            "status": "VARCHAR(30) NOT NULL DEFAULT 'uploaded'",
        },
        "sentences": {
            "type": "VARCHAR(50) NOT NULL DEFAULT 'sentence'",
            "chinese": "TEXT",
            "audio_path": "VARCHAR(500)",
            "audio_url": "VARCHAR(500)",
            "word_analysis": "TEXT",
            "grammar_analysis": "TEXT",
            "ai_explanation": "TEXT",
            "example_sentences": "TEXT",
        },
        "pronunciation_records": {
            "sentence_id": "INTEGER NOT NULL",
            "lesson_id": "INTEGER NOT NULL",
            "audio_path": "VARCHAR(500)",
            "recognized_text": "TEXT",
            "score": "FLOAT NOT NULL DEFAULT 0",
            "wer": "FLOAT",
            "accuracy": "FLOAT",
            "feedback": "TEXT",
            "errors": "TEXT",
            "created_at": "DATETIME",
        },
    }

    with engine.begin() as connection:
        for table, columns in required_columns.items():
            existing = {
                row[1]
                for row in connection.exec_driver_sql(
                    f"PRAGMA table_info({table})"
                )
            }

            for name, definition in columns.items():
                if name in existing:
                    continue

                connection.execute(
                    text(
                        f"ALTER TABLE {table} "
                        f"ADD COLUMN {name} {definition}"
                    )
                )
