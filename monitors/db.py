import sqlite3
from datetime import datetime

DB_NAME = "myeyeops.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id TEXT PRIMARY KEY,
            severity TEXT,
            message TEXT,
            status TEXT,
            cpu REAL,
            memory REAL,
            created_at TEXT,
            resolved_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def create_incident(incident):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO incidents (
            id, severity, message, status, cpu, memory, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        incident["id"],
        incident["severity"],
        incident["message"],
        incident["status"],
        incident["cpu"],
        incident["memory"],
        incident["created_at"].isoformat()
    ))

    conn.commit()
    conn.close()


def resolve_incident(incident_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE incidents
        SET status = ?, resolved_at = ?
        WHERE id = ?
    """, (
        "RESOLVED",
        datetime.now().isoformat(),
        incident_id
    ))

    conn.commit()
    conn.close()
