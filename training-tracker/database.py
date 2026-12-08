import os
import sqlite3
from pathlib import Path


def get_db_connection():
    if os.environ.get("TRACKER_DB_HOST"):
        import pymysql

        return pymysql.connect(
            host=os.environ["TRACKER_DB_HOST"],
            port=int(os.environ.get("TRACKER_DB_PORT", "3306")),
            user=os.environ["TRACKER_DB_USER"],
            password=os.environ["TRACKER_DB_PASSWORD"],
            database=os.environ.get("TRACKER_DB_NAME", "training_tracker"),
            charset="utf8mb4",
        )

    default_path = Path(__file__).resolve().parent / "data" / "training_tracker.sqlite3"
    path = Path(os.environ.get("TRACKER_DB_PATH", default_path)).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS treningslogg (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trening TEXT NOT NULL,
                minutter INTEGER NOT NULL CHECK (minutter > 0)
            )
        """)
        return connection
    except Exception:
        connection.close()
        raise


def execute(cursor, query, parameters=()):
    if not isinstance(cursor, sqlite3.Cursor):
        query = query.replace("?", "%s")
    cursor.execute(query, parameters)
