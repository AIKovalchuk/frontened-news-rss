import sqlite3
from app.config import DB_PATH
import os


class Storage:
    def __init__(self):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        self.conn = sqlite3.connect(DB_PATH)
        self._create_table()

    def _create_table(self):
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS published (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    link TEXT UNIQUE,
                    published_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def exists(self, link: str) -> bool:
        cursor = self.conn.execute("SELECT 1 FROM published WHERE link = ?", (link,))
        return cursor.fetchone() is not None

    def add(self, link: str):
        try:
            with self.conn:
                self.conn.execute("INSERT INTO published (link) VALUES (?)", (link,))
        except sqlite3.IntegrityError:
            pass
