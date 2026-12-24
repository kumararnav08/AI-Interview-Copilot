
import sqlite3
from datetime import datetime

DB_NAME = "interviews.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS interviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            score INTEGER NOT NULL,
            relevance INTEGER,
            accuracy INTEGER,
            clarity INTEGER,
            completeness INTEGER,
            strengths TEXT,
            weaknesses TEXT,
            suggestions TEXT,
            improved_answer TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_interview(role, question, answer, result):
    conn = get_connection()

    conn.execute("""
        INSERT INTO interviews (
            role, question, answer, score,
            relevance, accuracy, clarity, completeness,
            strengths, weaknesses, suggestions,
            improved_answer, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        role,
        question,
        answer,
        result["score"],
        result["relevance"],
        result["accuracy"],
        result["clarity"],
        result["completeness"],
        "\n".join(result["strengths"]),
        "\n".join(result["weaknesses"]),
        "\n".join(result["suggestions"]),
        result["improved_answer"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_all_interviews():
    conn = get_connection()

    rows = conn.execute("""
        SELECT id, role, question, answer, score,
               relevance, accuracy, clarity, completeness,
               strengths, weaknesses, suggestions,
               improved_answer, created_at
        FROM interviews
        ORDER BY id DESC
    """).fetchall()

    conn.close()
    return rows
