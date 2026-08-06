import sqlite3
import os

DB_PATH = 'database/database.db'
SCHEMA_PATH = 'database/schema.sql'

def init_db():
    # Ensure database directory exists
    os.makedirs('database', exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    print("Database initialized successfully from schema.sql!")

if __name__ == '__main__':
    init_db()