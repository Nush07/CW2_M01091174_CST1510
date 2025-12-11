import sqlite3
from typing import Iterable, Any

class DatabaseManager:
    """Handles SQLite database connections and queries."""

    def __init__(self, db_path: str):
        self._db_path = db_path
        self._conn: sqlite3.Connection | None = None

    def connect(self):
        if self._conn is None:
            self._conn = sqlite3.connect(self._db_path)

    def close(self):
        if self._conn:
            self._conn.close()
            self._conn = None

    def execute_query(self, sql: str, params: Iterable[Any] = ()):
        """For INSERT, UPDATE, DELETE"""
        if self._conn is None:
            self.connect()
        cur = self._conn.cursor()
        cur.execute(sql, tuple(params))
        self._conn.commit()
        return cur

    def fetch_one(self, sql: str, params: Iterable[Any] = ()):
        if self._conn is None:
            self.connect()
        cur = self._conn.cursor()
        cur.execute(sql, tuple(params))
        return cur.fetchone()

    def fetch_all(self, sql: str, params: Iterable[Any] = ()):
        if self._conn is None:
            self.connect()
        cur = self._conn.cursor()
        cur.execute(sql, tuple(params))
        return cur.fetchall()
