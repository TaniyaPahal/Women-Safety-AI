import sqlite3

def get_db_connection():
    conn = sqlite3.connect('database/database.db')
    conn.row_factory = sqlite3.Row
    return conn

class History:
    @staticmethod
    def add_record(user_id, location, time, situation, risk_level):
        conn = get_db_connection()
        conn.execute('INSERT INTO history (user_id, location, time, situation, risk_level) VALUES (?, ?, ?, ?, ?)',
                     (user_id, location, time, situation, risk_level))
        conn.commit()
        conn.close()

    @staticmethod
    def get_user_history(user_id):
        conn = get_db_connection()
        records = conn.execute('SELECT * FROM history WHERE user_id = ? ORDER BY id DESC', (user_id,)).fetchall()
        conn.close()
        return records