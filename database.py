
import sqlite3
from datetime import datetime

DB_NAME = "business_creator_v2.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            skills TEXT,
            interests TEXT,
            created_at TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            skill_gaps TEXT,
            business_ideas TEXT,
            business_plan TEXT,
            created_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


def save_user(name, skills, interests):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (name, skills, interests, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        name,
        skills,
        interests,
        datetime.now().isoformat()
    ))

    user_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return user_id


def save_report(user_id, skill_gaps, business_ideas, business_plan):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reports (
            user_id,
            skill_gaps,
            business_ideas,
            business_plan,
            created_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        user_id,
        skill_gaps,
        business_ideas,
        business_plan,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_reports(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, skill_gaps, business_ideas,
               business_plan, created_at
        FROM reports
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))

    reports = cursor.fetchall()
    conn.close()

    return reports
