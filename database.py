"""Database configuration and models for the workout tracking app."""

import json
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List
import sqlite3

# Database file location
DB_PATH = Path("workout_data.db")


def init_db():
    """Initialize the database with required tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Users table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            apple_id TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE,
            name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """
    )

    # Workout plans table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS workout_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            description TEXT,
            duration_weeks INTEGER,
            plan_data TEXT NOT NULL,
            is_active BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """
    )

    # Workout logs table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS workout_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            plan_id INTEGER,
            exercise_name TEXT NOT NULL,
            sets INTEGER,
            reps INTEGER,
            weight REAL,
            notes TEXT,
            date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (plan_id) REFERENCES workout_plans(id)
        )
    """
    )

    # Progress metrics table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS progress_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            metric_type TEXT NOT NULL,
            value REAL NOT NULL,
            date DATE NOT NULL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """
    )

    # Per-exercise check-offs for a plan's daily workouts
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS plan_checkins (
            plan_id INTEGER NOT NULL,
            day_number INTEGER NOT NULL,
            exercise_idx INTEGER NOT NULL,
            completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (plan_id, day_number, exercise_idx),
            FOREIGN KEY (plan_id) REFERENCES workout_plans(id)
        )
    """
    )

    conn.commit()
    conn.close()


def set_exercise_done(plan_id: int, day_number: int, exercise_idx: int, done: bool):
    """Check or uncheck an exercise for a plan day."""
    conn = sqlite3.connect(DB_PATH)
    if done:
        conn.execute(
            "INSERT OR IGNORE INTO plan_checkins (plan_id, day_number, exercise_idx) VALUES (?, ?, ?)",
            (plan_id, day_number, exercise_idx),
        )
    else:
        conn.execute(
            "DELETE FROM plan_checkins WHERE plan_id = ? AND day_number = ? AND exercise_idx = ?",
            (plan_id, day_number, exercise_idx),
        )
    conn.commit()
    conn.close()


def get_checkins(plan_id: int) -> set:
    """Return the set of (day_number, exercise_idx) completed for a plan."""
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT day_number, exercise_idx FROM plan_checkins WHERE plan_id = ?", (plan_id,)
    ).fetchall()
    conn.close()
    return {(d, i) for d, i in rows}


def get_user(apple_id: str) -> Optional[Dict]:
    """Get or create user by Apple ID."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Check if user exists
    cursor.execute("SELECT * FROM users WHERE apple_id = ?", (apple_id,))
    user = cursor.fetchone()

    if not user:
        # Create new user
        cursor.execute(
            "INSERT INTO users (apple_id) VALUES (?)",
            (apple_id,),
        )
        conn.commit()
        cursor.execute("SELECT * FROM users WHERE apple_id = ?", (apple_id,))
        user = cursor.fetchone()

    conn.close()
    return dict(user) if user else None


def update_user(user_id: int, email: str = None, name: str = None):
    """Update user information."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if email and name:
        cursor.execute(
            "UPDATE users SET email = ?, name = ? WHERE id = ?",
            (email, name, user_id),
        )
    elif email:
        cursor.execute("UPDATE users SET email = ? WHERE id = ?", (email, user_id))
    elif name:
        cursor.execute("UPDATE users SET name = ? WHERE id = ?", (name, user_id))

    conn.commit()
    conn.close()


def save_workout_plan(
    user_id: int, name: str, description: str, duration_weeks: int, plan_data: Dict
) -> int:
    """Save a workout plan."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Deactivate other plans
    cursor.execute("UPDATE workout_plans SET is_active = 0 WHERE user_id = ?", (user_id,))

    # Insert new plan
    cursor.execute(
        """
        INSERT INTO workout_plans (user_id, name, description, duration_weeks, plan_data, is_active)
        VALUES (?, ?, ?, ?, ?, 1)
        """,
        (user_id, name, description, duration_weeks, json.dumps(plan_data)),
    )

    conn.commit()
    plan_id = cursor.lastrowid
    conn.close()

    return plan_id


def activate_plan(user_id: int, plan_id: int):
    """Make an existing plan active without duplicating it (keeps check-offs)."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE workout_plans SET is_active = 0 WHERE user_id = ?", (user_id,))
    conn.execute("UPDATE workout_plans SET is_active = 1 WHERE id = ? AND user_id = ?", (plan_id, user_id))
    conn.commit()
    conn.close()


def get_active_plan(user_id: int) -> Optional[Dict]:
    """Get the active workout plan for a user."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM workout_plans 
        WHERE user_id = ? AND is_active = 1
        ORDER BY created_at DESC LIMIT 1
        """,
        (user_id,),
    )

    plan = cursor.fetchone()
    conn.close()

    if plan:
        plan_dict = dict(plan)
        plan_dict["plan_data"] = json.loads(plan_dict["plan_data"])
        return plan_dict

    return None


def get_all_plans(user_id: int) -> List[Dict]:
    """Get all workout plans for a user."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM workout_plans WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,),
    )

    plans = cursor.fetchall()
    conn.close()

    result = []
    for plan in plans:
        plan_dict = dict(plan)
        plan_dict["plan_data"] = json.loads(plan_dict["plan_data"])
        result.append(plan_dict)

    return result


def log_workout(
    user_id: int,
    plan_id: Optional[int],
    exercise_name: str,
    sets: int,
    reps: int,
    weight: Optional[float],
    notes: str,
    date: str,
) -> int:
    """Log a workout exercise."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO workout_logs (user_id, plan_id, exercise_name, sets, reps, weight, notes, date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (user_id, plan_id, exercise_name, sets, reps, weight, notes, date),
    )

    conn.commit()
    log_id = cursor.lastrowid
    conn.close()

    return log_id


def get_workout_logs(user_id: int, start_date: str = None, end_date: str = None) -> List[Dict]:
    """Get workout logs for a user."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if start_date and end_date:
        cursor.execute(
            """
            SELECT * FROM workout_logs 
            WHERE user_id = ? AND date BETWEEN ? AND ?
            ORDER BY date DESC
            """,
            (user_id, start_date, end_date),
        )
    elif start_date:
        cursor.execute(
            """
            SELECT * FROM workout_logs 
            WHERE user_id = ? AND date >= ?
            ORDER BY date DESC
            """,
            (user_id, start_date),
        )
    else:
        cursor.execute(
            "SELECT * FROM workout_logs WHERE user_id = ? ORDER BY date DESC",
            (user_id,),
        )

    logs = cursor.fetchall()
    conn.close()

    return [dict(log) for log in logs]


def log_progress_metric(
    user_id: int, metric_type: str, value: float, date: str, notes: str = None
):
    """Log a progress metric (weight, body fat %, etc)."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO progress_metrics (user_id, metric_type, value, date, notes)
        VALUES (?, ?, ?, ?, ?)
        """,
        (user_id, metric_type, value, date, notes),
    )

    conn.commit()
    conn.close()


def get_progress_metrics(user_id: int, metric_type: str = None) -> List[Dict]:
    """Get progress metrics for a user."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if metric_type:
        cursor.execute(
            """
            SELECT * FROM progress_metrics 
            WHERE user_id = ? AND metric_type = ?
            ORDER BY date ASC
            """,
            (user_id, metric_type),
        )
    else:
        cursor.execute(
            "SELECT * FROM progress_metrics WHERE user_id = ? ORDER BY date ASC",
            (user_id,),
        )

    metrics = cursor.fetchall()
    conn.close()

    return [dict(metric) for metric in metrics]
