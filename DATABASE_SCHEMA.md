# Database Schema Reference

## Overview
The Workout Tracker uses SQLite to store all user data persistently. Data is organized into 4 main tables with relationships.

## Database File
- **Location:** `workout_data.db` (created in app directory)
- **Type:** SQLite3
- **Persistence:** Survives app restarts
- **Data Privacy:** Each user has isolated data via Apple ID

---

## Tables

### 1. `users` Table

Stores user account information.

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    apple_id TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE,
    name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Unique user identifier (Primary Key) |
| `apple_id` | TEXT | Apple ID (from authentication) - unique per user |
| `email` | TEXT | User's email address (optional) |
| `name` | TEXT | User's display name (optional) |
| `created_at` | TIMESTAMP | Account creation date |
| `updated_at` | TIMESTAMP | Last profile update |

**Example:**
```
id: 1
apple_id: "001234.abcd.5678"
email: "user@example.com"
name: "John Doe"
created_at: 2026-11-28 12:00:00
updated_at: 2026-11-28 12:00:00
```

---

### 2. `workout_plans` Table

Stores workout plan information and structure.

```sql
CREATE TABLE workout_plans (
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
```

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Unique plan identifier (Primary Key) |
| `user_id` | INTEGER | Owner's user ID (Foreign Key to users) |
| `name` | TEXT | Plan name (e.g., "21-Week Upper/Lower Split") |
| `description` | TEXT | Plan description and goals |
| `duration_weeks` | INTEGER | Total duration in weeks (e.g., 21) |
| `plan_data` | TEXT | Full plan structure as JSON |
| `is_active` | BOOLEAN | True if this is the user's current plan |
| `created_at` | TIMESTAMP | When plan was selected |
| `updated_at` | TIMESTAMP | Last modification |

**Example:**
```
id: 1
user_id: 1
name: "21-Week Upper/Lower Split - Muscle Building"
description: "Science-backed 4-day split for hypertrophy"
duration_weeks: 21
is_active: 1
created_at: 2026-11-28 12:30:00
plan_data: {...JSON structure...}
```

**plan_data Structure:**
```json
{
  "name": "21-Week Upper/Lower Split - Muscle Building",
  "description": "...",
  "duration_weeks": 21,
  "weeks": {
    "weeks_1_7": {
      "name": "Phase 1: Foundation",
      "focus": "...",
      "days": {
        "day_1": {
          "name": "Upper Body A",
          "exercises": [
            {
              "name": "Barbell Bench Press",
              "sets": 3,
              "reps": "6-8",
              "notes": "..."
            }
          ]
        }
      }
    }
  }
}
```

---

### 3. `workout_logs` Table

Stores individual workout exercise logs.

```sql
CREATE TABLE workout_logs (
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
```

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Unique log identifier (Primary Key) |
| `user_id` | INTEGER | User who logged it (Foreign Key to users) |
| `plan_id` | INTEGER | Associated workout plan (Foreign Key, optional) |
| `exercise_name` | TEXT | Name of exercise performed |
| `sets` | INTEGER | Number of sets |
| `reps` | INTEGER | Reps per set (or rep range like 6-8) |
| `weight` | REAL | Weight used in pounds (optional) |
| `notes` | TEXT | User notes (form feedback, RPE, etc.) |
| `date` | DATE | Date of workout (YYYY-MM-DD) |
| `created_at` | TIMESTAMP | When log was entered |

**Example:**
```
id: 1
user_id: 1
plan_id: 1
exercise_name: "Barbell Bench Press"
sets: 3
reps: 8
weight: 225.0
notes: "Good form, felt strong"
date: 2026-11-28
created_at: 2026-11-28 15:30:00
```

---

### 4. `progress_metrics` Table

Stores body metrics like weight, body fat %, measurements.

```sql
CREATE TABLE progress_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    metric_type TEXT NOT NULL,
    value REAL NOT NULL,
    date DATE NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
```

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Unique metric identifier (Primary Key) |
| `user_id` | INTEGER | User who logged it (Foreign Key to users) |
| `metric_type` | TEXT | Type of metric (Weight, Body Fat %, Measurements) |
| `value` | REAL | Numeric value of metric |
| `date` | DATE | Date of measurement (YYYY-MM-DD) |
| `notes` | TEXT | Additional notes |
| `created_at` | TIMESTAMP | When metric was logged |

**Example:**
```
id: 1
user_id: 1
metric_type: "Weight"
value: 185.5
date: 2026-11-28
notes: "Morning weight, fasted"
created_at: 2026-11-28 08:00:00
```

---

## Relationships

```
users (1) ──→ (∞) workout_plans
              ├─→ is_active = 1 (only one active per user)
              └─→ plan_data contains full exercise structure

users (1) ──→ (∞) workout_logs
              ├─→ Logged exercises for user
              └─→ Optional FK to workout_plans

users (1) ──→ (∞) progress_metrics
              └─→ Body composition tracking
```

---

## Common Queries

### Get All Workouts for a User
```sql
SELECT * FROM workout_logs 
WHERE user_id = 1 
ORDER BY date DESC;
```

### Get Active Plan
```sql
SELECT * FROM workout_plans 
WHERE user_id = 1 AND is_active = 1;
```

### Get Exercise Progress
```sql
SELECT date, sets, reps, weight
FROM workout_logs
WHERE user_id = 1 AND exercise_name = 'Barbell Bench Press'
ORDER BY date ASC;
```

### Get Weight Progress
```sql
SELECT date, value
FROM progress_metrics
WHERE user_id = 1 AND metric_type = 'Weight'
ORDER BY date ASC;
```

### Get Workout Statistics
```sql
SELECT 
    COUNT(DISTINCT exercise_name) as unique_exercises,
    SUM(sets) as total_sets,
    AVG(weight) as avg_weight
FROM workout_logs
WHERE user_id = 1;
```

### Get This Week's Workouts
```sql
SELECT * FROM workout_logs
WHERE user_id = 1 
AND date BETWEEN date('now', '-7 days') AND date('now')
ORDER BY date DESC;
```

---

## Data Types

| SQLite Type | Python Type | Purpose |
|------------|------------|---------|
| INTEGER | int | Whole numbers, IDs |
| REAL | float | Decimal numbers (weight) |
| TEXT | str | Strings, JSON data |
| DATE | str (YYYY-MM-DD) | Dates |
| TIMESTAMP | str (ISO format) | Date and time |
| BOOLEAN | int (0 or 1) | True/False flags |

---

## Database Initialization

The database is automatically initialized when the app starts:

1. **Check if database exists** - If not, create it
2. **Create tables** - Run CREATE TABLE statements
3. **Apply schema** - Ensure all tables and columns exist
4. **Ready for use** - App can now read/write data

```python
# Initialize on app startup
from database import init_db
init_db()
```

---

## Backup & Recovery

### Manual Backup
```bash
# Copy database file to safe location
cp workout_data.db workout_data.db.backup
```

### Restore from Backup
```bash
# Restore backup (WARNING: Overwrites current data)
cp workout_data.db.backup workout_data.db
```

### Reset Database (WARNING: Deletes all data)
```bash
# Remove database file
rm workout_data.db

# Restart app to recreate empty database
uv run streamlit run streamlit_app.py
```

---

## Performance Considerations

- **Index Optimization:** Currently no indexes (acceptable for <10k records)
- **For Large Scale:** Add indexes on `user_id`, `exercise_name`, `date`
- **Cloud Deployment:** Consider PostgreSQL for scalability
- **Data Export:** Use SQLite tools to export to CSV

---

## Future Enhancements

- [ ] Add indexes for better query performance
- [ ] Support for PostgreSQL backend
- [ ] Data export to CSV/JSON
- [ ] Automated backups
- [ ] Data encryption for sensitive fields
- [ ] Cloud sync support

---

**Last Updated:** November 2026
**Database Version:** 1.0
