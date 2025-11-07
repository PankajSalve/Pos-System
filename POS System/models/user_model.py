import sqlite3

class UserModel:
    def __init__(self):
        self.conn = sqlite3.connect("pos.db")
        self.create_table()
        self.conn.close()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                role TEXT NOT NULL
            )
        """)
        # Add default admin
        cursor.execute("INSERT OR IGNORE INTO users (username, role) VALUES ('admin', 'Admin')")
        self.conn.commit()

    def get_user(self, username):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        cursor.execute("SELECT username, role FROM users WHERE username=?", (username,))
        user = cursor.fetchone()
        conn.close()
        return user

    def add_user(self, username, role):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, role) VALUES (?, ?)", (username, role))
        conn.commit()
        conn.close()
