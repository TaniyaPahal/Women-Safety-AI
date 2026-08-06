import sqlite3
import os

db_path = "database/women_safety.db"
schema_path = "database/schema.sql"

conn = sqlite3.connect(db_path)

with open(schema_path, "r") as f:
    conn.executescript(f.read())

conn.commit()
conn.close()

print("Database Created Successfully!")