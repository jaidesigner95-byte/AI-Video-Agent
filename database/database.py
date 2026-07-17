import sqlite3
import pickle
from pathlib import Path


class Database:
    def __init__(self):

        self.db_path = Path("database/agent.db")
        self.db_path.parent.mkdir(exist_ok=True)

        self.connection = sqlite3.connect(self.db_path)
        self.cursor = self.connection.cursor()

        self.create_tables()

    # ======================================================
    # TABLES
    # ======================================================

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS people(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            embedding BLOB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS processed_videos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT UNIQUE,
            processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS clips(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            start_time REAL,
            end_time REAL,
            output_file TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings(
            key TEXT PRIMARY KEY,
            value TEXT
        )
        """)

        self.connection.commit()

    # ======================================================
    # PEOPLE
    # ======================================================

    def save_person(self, name, embedding):

        binary = pickle.dumps(embedding)

        self.cursor.execute("""
        INSERT OR REPLACE INTO people(name, embedding)
        VALUES(?, ?)
        """, (name, binary))

        self.connection.commit()

    def get_people(self):

        self.cursor.execute("""
        SELECT id, name, created_at
        FROM people
        """)

        return self.cursor.fetchall()

    def load_embedding(self, name):

        self.cursor.execute("""
        SELECT embedding
        FROM people
        WHERE name = ?
        """, (name,))

        row = self.cursor.fetchone()

        if row is None:
            return None

        return pickle.loads(row[0])

    # ======================================================
    # VIDEOS
    # ======================================================

    def is_video_processed(self, filename):

        self.cursor.execute("""
        SELECT id
        FROM processed_videos
        WHERE filename = ?
        """, (filename,))

        return self.cursor.fetchone() is not None

    def add_processed_video(self, filename):

        self.cursor.execute("""
        INSERT INTO processed_videos(filename)
        VALUES(?)
        """, (filename,))

        self.connection.commit()

    # ======================================================
    # CLIPS
    # ======================================================

    def add_clip(self, filename, start_time, end_time, output_file):

        self.cursor.execute("""
        INSERT INTO clips(
            filename,
            start_time,
            end_time,
            output_file
        )
        VALUES(?,?,?,?)
        """, (
            filename,
            start_time,
            end_time,
            output_file
        ))

        self.connection.commit()

    # ======================================================
    # SETTINGS
    # ======================================================

    def save_setting(self, key, value):

        self.cursor.execute("""
        INSERT OR REPLACE INTO settings(
            key,
            value
        )
        VALUES(?,?)
        """, (key, str(value)))

        self.connection.commit()

    def get_setting(self, key):

        self.cursor.execute("""
        SELECT value
        FROM settings
        WHERE key = ?
        """, (key,))

        row = self.cursor.fetchone()

        if row:
            return row[0]

        return None

    # ======================================================
    # CLOSE
    # ======================================================

    def close(self):

        self.connection.close()
        