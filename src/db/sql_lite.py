import sqlite3

# Global shared DB connection
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

def initialize_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS KAFKA_CONSUMED (
        message_id TEXT PRIMARY KEY,
        key TEXT NOT NULL,
        value TEXT NOT NULL
    )
    """)

def insert_row(message_id: str, key: str, value: str):
    cursor.execute(
        "INSERT INTO KAFKA_CONSUMED (message_id, key, value) VALUES (?, ?, ?)",
        (message_id, key, value)
    )
    conn.commit()

def display_messages():
    cursor.execute("SELECT * FROM KAFKA_CONSUMED")
    rows = cursor.fetchall()
    print("Printing DB Results: \n")
    for row in rows:
        print(row)
