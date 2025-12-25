import sqlite3
from datetime import datetime, timezone

def connect():
    return sqlite3.connect("data/volunteer_data.db")

def now():
    return datetime.now(timezone.utc).isoformat()
