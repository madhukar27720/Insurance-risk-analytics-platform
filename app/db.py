import sqlite3
from pathlib import Path

DB_PATH = Path("data/insurance.db")
DB_PATH.parent.mkdir(exist_ok=True)

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS policies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            age INTEGER NOT NULL,
            annual_income REAL NOT NULL,
            vehicle_age INTEGER NOT NULL,
            claims_last_3_years INTEGER NOT NULL,
            coverage_amount REAL NOT NULL,
            risk_score REAL NOT NULL,
            risk_level TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
