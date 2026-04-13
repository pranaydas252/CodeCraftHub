"""
seed_data.py — Populate courses.json with sample courses for testing.
Run once before starting the API: python seed_data.py
"""

import json
from datetime import datetime

sample_courses = [
    {
        "id": 1,
        "name": "Python Basics",
        "description": "Learn Python fundamentals: variables, loops, functions, and OOP.",
        "target_date": "2025-06-30",
        "status": "Completed",
        "created_at": "2025-01-10 09:00:00",
    },
    {
        "id": 2,
        "name": "Flask Web Development",
        "description": "Build REST APIs and web applications using the Flask framework.",
        "target_date": "2025-08-31",
        "status": "In Progress",
        "created_at": "2025-03-01 11:15:00",
    },
    {
        "id": 3,
        "name": "JavaScript for Beginners",
        "description": "Master JS basics: DOM manipulation, events, and async programming.",
        "target_date": "2025-10-15",
        "status": "Not Started",
        "created_at": "2025-04-05 14:30:00",
    },
    {
        "id": 4,
        "name": "React Frontend Development",
        "description": "Create modern UIs with React, hooks, state management, and routing.",
        "target_date": "2025-12-31",
        "status": "Not Started",
        "created_at": "2025-04-05 14:35:00",
    },
    {
        "id": 5,
        "name": "SQL & Database Design",
        "description": "Learn relational databases, SQL queries, joins, and schema design.",
        "target_date": "2025-09-30",
        "status": "In Progress",
        "created_at": "2025-02-20 10:00:00",
    },
]

with open("courses.json", "w") as f:
    json.dump(sample_courses, f, indent=2)

print(f"✅ Seeded courses.json with {len(sample_courses)} sample courses.")