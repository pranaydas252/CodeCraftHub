"""
CodeCraftHub - A Personalized Learning Platform API
Built with Flask | Data stored in JSON file
"""

from flask import Flask, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# ─── Configuration ────────────────────────────────────────────────────────────
DATA_FILE = "courses.json"
VALID_STATUSES = ["Not Started", "In Progress", "Completed"]


# ─── Helper Functions ─────────────────────────────────────────────────────────

def load_courses():
    """Read all courses from the JSON file.
    Returns an empty list if the file doesn't exist yet.
    """
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_courses(courses):
    """Write the full courses list back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(courses, f, indent=2)


def get_next_id(courses):
    """Generate the next unique integer ID."""
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


def find_course(courses, course_id):
    """Find a single course by ID. Returns (course, index) or (None, -1)."""
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            return course, index
    return None, -1


def error(message, status_code):
    """Shorthand for returning a JSON error response."""
    return jsonify({"error": message}), status_code


# ─── Routes ───────────────────────────────────────────────────────────────────

# POST /api/courses — Add a new course
@app.route("/api/courses", methods=["POST"])
def create_course():
    data = request.get_json()
    if not data:
        return error("Request body must be JSON", 400)

    # Validate required fields
    required = ["name", "description", "target_date"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing required fields: {', '.join(missing)}", 400)

    # Validate status if provided
    status = data.get("status", "Not Started")
    if status not in VALID_STATUSES:
        return error(f"Status must be one of: {', '.join(VALID_STATUSES)}", 400)

    courses = load_courses()

    new_course = {
        "id": get_next_id(courses),
        "name": data["name"].strip(),
        "description": data["description"].strip(),
        "target_date": data["target_date"],
        "status": status,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


# GET /api/courses — Get all courses (with optional ?status= filter)
@app.route("/api/courses", methods=["GET"])
def get_courses():
    courses = load_courses()

    status_filter = request.args.get("status")
    if status_filter:
        if status_filter not in VALID_STATUSES:
            return error(f"Invalid status filter. Must be one of: {', '.join(VALID_STATUSES)}", 400)
        courses = [c for c in courses if c["status"] == status_filter]

    return jsonify({
        "total": len(courses),
        "courses": courses
    })


# GET /api/courses/stats — Get course statistics  ← must come BEFORE /<id>
@app.route("/api/courses/stats", methods=["GET"])
def get_stats():
    courses = load_courses()
    total = len(courses)

    stats = {
        "total_courses": total,
        "by_status": {
            "Not Started": 0,
            "In Progress": 0,
            "Completed": 0,
        },
        "completion_rate": "0%",
    }

    for course in courses:
        stats["by_status"][course["status"]] += 1

    if total > 0:
        pct = round((stats["by_status"]["Completed"] / total) * 100, 1)
        stats["completion_rate"] = f"{pct}%"

    return jsonify(stats)


# GET /api/courses/search?q=term — Search courses by name or description
@app.route("/api/courses/search", methods=["GET"])
def search_courses():
    query = request.args.get("q", "").strip().lower()
    if not query:
        return error("Please provide a search term using ?q=your_term", 400)

    courses = load_courses()
    results = [
        c for c in courses
        if query in c["name"].lower() or query in c["description"].lower()
    ]

    return jsonify({
        "query": query,
        "total": len(results),
        "courses": results,
    })


# GET /api/courses/<id> — Get a specific course
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = load_courses()
    course, _ = find_course(courses, course_id)
    if course is None:
        return error(f"Course with id {course_id} not found", 404)
    return jsonify(course)


# PUT /api/courses/<id> — Update a course
@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json()
    if not data:
        return error("Request body must be JSON", 400)

    courses = load_courses()
    course, index = find_course(courses, course_id)
    if course is None:
        return error(f"Course with id {course_id} not found", 404)

    # Validate status if being updated
    if "status" in data and data["status"] not in VALID_STATUSES:
        return error(f"Status must be one of: {', '.join(VALID_STATUSES)}", 400)

    # Only update fields that were sent
    updatable = ["name", "description", "target_date", "status"]
    for field in updatable:
        if field in data:
            courses[index][field] = data[field]

    save_courses(courses)
    return jsonify(courses[index])


# DELETE /api/courses/<id> — Delete a course
@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = load_courses()
    course, index = find_course(courses, course_id)
    if course is None:
        return error(f"Course with id {course_id} not found", 404)

    deleted = courses.pop(index)
    save_courses(courses)

    return jsonify({
        "message": f"Course '{deleted['name']}' deleted successfully",
        "deleted_course": deleted,
    })


# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("🚀 CodeCraftHub API is running!")
    print("   Visit http://127.0.0.1:5000/api/courses to get started\n")
    app.run(debug=True)