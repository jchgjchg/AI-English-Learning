import sqlite3


conn = sqlite3.connect("nce.db")

cursor = conn.cursor()


columns = [
    ("translation", "TEXT"),
    ("grammar_note", "TEXT"),
    ("ai_explanation", "TEXT"),
    ("created_at", "DATETIME"),
]


for name, dtype in columns:

    try:
        cursor.execute(
            f"ALTER TABLE lessons ADD COLUMN {name} {dtype}"
        )

        print(f"Added {name}")

    except sqlite3.OperationalError:
        print(f"{name} already exists")


conn.commit()
conn.close()


print("Database upgrade complete")