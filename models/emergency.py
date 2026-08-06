import sqlite3

def get_db_connection():
    conn = sqlite3.connect('database/database.db')
    conn.row_factory = sqlite3.Row
    return conn

class Emergency:
    @staticmethod
    def add_contact(user_id, name, phone):
        conn = get_db_connection()
        conn.execute('INSERT INTO emergency_contacts (user_id, name, phone) VALUES (?, ?, ?)', (user_id, name, phone))
        conn.commit()
        conn.close()

    @staticmethod
    def get_contacts(user_id):
        conn = get_db_connection()
        contacts = conn.execute('SELECT * FROM emergency_contacts WHERE user_id = ?', (user_id,)).fetchall()
        conn.close()
        return contacts