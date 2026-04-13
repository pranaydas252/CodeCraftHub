# CodeCraftHub

A beginner-friendly REST API for tracking developer learning courses.
Built with Python and Flask. All data is stored in a plain JSON file — no database required.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Project Structure](#project-structure)
4. [Installation](#installation)
5. [Running the Application](#running-the-application)
6. [API Endpoints](#api-endpoints)
7. [Testing with Postman](#testing-with-postman)
8. [Troubleshooting](#troubleshooting)

---

## Project Overview

CodeCraftHub is a learning tracker that lets developers manage a personal list of courses
they want to study. It is designed as a teaching project for people who are learning how
REST APIs work for the first time.

A REST API (Representational State Transfer) is a way for software to communicate over
the internet using standard HTTP methods: GET, POST, PUT, and DELETE. Instead of opening
a web page in a browser, a client (like Postman or a mobile app) sends requests to a
server and receives structured data back, usually in JSON format.

JSON (JavaScript Object Notation) is a lightweight text format for storing and exchanging
data. It looks like a Python dictionary and is easy to read. Example:

```json
{
  "id": 1,
  "name": "Python Basics",
  "status": "In Progress"
}
```

This project stores all course data in a single JSON file on disk. Each time a request
arrives, the application reads that file, performs the required operation, and writes the
result back. This approach keeps the code simple and easy to follow without introducing
the complexity of a database.

---

## Features

- Add new courses to your learning list
- View all courses or look up a single course by its ID
- Update any field of a course (name, description, target date, or status)
- Delete courses you no longer need
- Filter courses by status (Not Started, In Progress, Completed)
- Search courses by keyword across name and description
- View a summary dashboard showing progress statistics
- Automatic ID generation — no manual ID management required
- JSON file is created automatically on the first request

---

## Project Structure

```
CodeCraftHub/
|
|-- app.py              Main application file. Contains all routes and helper functions.
|-- courses.json        Data file. Created automatically when you first add a course.
|-- seed_data.py        Optional script that loads 5 sample courses for testing.
|-- requirements.txt    Lists the Python packages needed to run the project.
|-- README.md           This documentation file.
```

### What each file does

**app.py** is the heart of the project. It contains:
- Three helper functions that handle reading and writing the JSON file
- Seven route functions, one for each API endpoint
- Input validation and error handling for every route

**courses.json** is created automatically the first time you add a course. You do not
need to create it manually. After adding data it will look like this:

```json
[
  {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals including variables, loops, and functions",
    "target_date": "2025-12-31",
    "status": "Not Started",
    "created_at": "2025-04-13 10:30:00"
  }
]
```

**seed_data.py** is a one-time utility script. Run it before starting the server if you
want sample data to experiment with immediately, rather than building your list from
scratch.

---

## Installation

Follow these steps in order. Each step must succeed before moving to the next.

### Step 1 — Confirm Python is installed

Open a terminal (Command Prompt, PowerShell, or Terminal on Mac/Linux) and run:

```
python --version
```

You should see output like "Python 3.10.0" or higher. If you see an error, download
Python from https://www.python.org/downloads and install it before continuing.

### Step 2 — Download or copy the project files

Place all four project files in a single folder on your computer. This example uses
the Desktop, but any location works:

```
C:\Users\YourName\Desktop\CodeCraftHub\   (Windows)
~/Desktop/CodeCraftHub/                   (Mac or Linux)
```

### Step 3 — Open a terminal in the project folder

Windows (PowerShell):
```
cd C:\Users\YourName\Desktop\CodeCraftHub
```

Mac or Linux:
```
cd ~/Desktop/CodeCraftHub
```

Confirm you are in the right place by listing the files:
```
ls        (Mac or Linux)
dir       (Windows)
```

You should see app.py, requirements.txt, seed_data.py, and README.md listed.

### Step 4 — Install dependencies

Run this command to install Flask, which is the only external package this project needs:

```
pip install -r requirements.txt
```

You should see output ending in "Successfully installed flask-...". If pip is not
recognised, try pip3 instead.

### Step 5 — Load sample data (optional but recommended)

This step creates courses.json pre-filled with five sample courses so you have real
data to work with immediately:

```
python seed_data.py
```

Expected output:
```
Seeded courses.json with 5 sample courses.
```

---

## Running the Application

### Start the server

From inside the CodeCraftHub folder, run:

```
python app.py
```

You should see output similar to this:

```
CodeCraftHub API is running!
   Visit http://127.0.0.1:5000/api/courses to get started

 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

The server is now running and listening for requests. Keep this terminal open for as
long as you want to use the API. To stop the server, press Ctrl + C.

### Verify it is working

Open a browser and go to:

```
http://127.0.0.1:5000/api/courses
```

If you ran seed_data.py earlier, you will see a JSON response with five courses. If
you skipped that step, you will see an empty list:

```json
{
  "total": 0,
  "courses": []
}
```

Both responses mean the server is running correctly.

---

## API Endpoints

### Understanding the terminology

- **Endpoint** — a URL that the API responds to, such as /api/courses
- **HTTP Method** — the type of action being requested (GET reads data, POST creates,
  PUT updates, DELETE removes)
- **Request body** — JSON data sent along with POST and PUT requests
- **Response** — the JSON data the server sends back
- **Status code** — a number included in every response indicating success or failure
  (200 means OK, 201 means Created, 404 means Not Found, 400 means Bad Request)

---

### Course data structure

Every course stored and returned by the API has this shape:

```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn Python fundamentals including variables, loops, and functions",
  "target_date": "2025-12-31",
  "status": "Not Started",
  "created_at": "2025-04-13 10:30:00"
}
```

The status field must always be one of these three exact values:
- "Not Started"
- "In Progress"
- "Completed"

The id and created_at fields are set automatically by the server. You do not
include them when creating a course.

---

### POST /api/courses — Add a new course

Creates a new course and saves it to courses.json.

Required fields: name, description, target_date
Optional fields: status (defaults to "Not Started" if omitted)

Request body:
```json
{
  "name": "Python Basics",
  "description": "Learn Python fundamentals including variables, loops, and functions",
  "target_date": "2025-12-31",
  "status": "Not Started"
}
```

Successful response (status 201):
```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn Python fundamentals including variables, loops, and functions",
  "target_date": "2025-12-31",
  "status": "Not Started",
  "created_at": "2025-04-13 10:30:00"
}
```

---

### GET /api/courses — Get all courses

Returns every course in the list. Optionally filter by status using a query parameter.

No request body needed.

Successful response (status 200):
```json
{
  "total": 2,
  "courses": [
    {
      "id": 1,
      "name": "Python Basics",
      "description": "Learn Python fundamentals",
      "target_date": "2025-12-31",
      "status": "Not Started",
      "created_at": "2025-04-13 10:30:00"
    },
    {
      "id": 2,
      "name": "Flask Web Development",
      "description": "Build REST APIs with Flask",
      "target_date": "2025-08-31",
      "status": "In Progress",
      "created_at": "2025-04-13 11:00:00"
    }
  ]
}
```

To filter by status, add ?status= to the URL:

```
GET /api/courses?status=In Progress
GET /api/courses?status=Completed
GET /api/courses?status=Not Started
```

---

### GET /api/courses/stats — Get statistics

Returns a summary of your learning progress. Use this as a quick dashboard overview.

No request body needed.

Successful response (status 200):
```json
{
  "total_courses": 5,
  "by_status": {
    "Not Started": 2,
    "In Progress": 2,
    "Completed": 1
  },
  "completion_rate": "20.0%"
}
```

---

### GET /api/courses/search — Search courses

Searches for courses where the name or description contains the given keyword.
The search is not case-sensitive, so "python" will match "Python" and "PYTHON".

Add ?q= to the URL with your search term:

```
GET /api/courses/search?q=python
GET /api/courses/search?q=flask
```

Successful response (status 200):
```json
{
  "query": "python",
  "total": 1,
  "courses": [
    {
      "id": 1,
      "name": "Python Basics",
      "description": "Learn Python fundamentals",
      "target_date": "2025-12-31",
      "status": "Not Started",
      "created_at": "2025-04-13 10:30:00"
    }
  ]
}
```

---

### GET /api/courses/{id} — Get a specific course

Returns a single course identified by its numeric ID.

Replace {id} in the URL with the actual course ID number:

```
GET /api/courses/1
GET /api/courses/3
```

Successful response (status 200):
```json
{
  "id": 1,
  "name": "Python Basics",
  "description": "Learn Python fundamentals",
  "target_date": "2025-12-31",
  "status": "Not Started",
  "created_at": "2025-04-13 10:30:00"
}
```

Error response if ID does not exist (status 404):
```json
{
  "error": "Course with id 99 not found"
}
```

---

### PUT /api/courses/{id} — Update a course

Updates one or more fields of an existing course. You only need to include the fields
you want to change — you do not have to resend the entire course object.

To mark a course as started:
```json
{
  "status": "In Progress"
}
```

To update the name and target date:
```json
{
  "name": "Advanced Python",
  "target_date": "2026-03-31"
}
```

Successful response (status 200) — returns the full updated course:
```json
{
  "id": 1,
  "name": "Advanced Python",
  "description": "Learn Python fundamentals",
  "target_date": "2026-03-31",
  "status": "In Progress",
  "created_at": "2025-04-13 10:30:00"
}
```

---

### DELETE /api/courses/{id} — Delete a course

Permanently removes a course from the list.

No request body needed. Replace {id} with the course ID to delete:

```
DELETE /api/courses/1
```

Successful response (status 200):
```json
{
  "message": "Course 'Python Basics' deleted successfully",
  "deleted_course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "Not Started",
    "created_at": "2025-04-13 10:30:00"
  }
}
```

---

## Testing with Postman

Postman is a free application that provides a graphical interface for sending API
requests. It is significantly easier to use than command-line tools, especially
when sending JSON request bodies.

Download Postman at: https://www.postman.com/downloads

### Setting up a collection

1. Open Postman and click "New" then "Collection"
2. Name the collection "CodeCraftHub"
3. Add a variable named base_url with the value http://127.0.0.1:5000
4. Save requests into this collection as you test them

Using the variable means every request URL starts with {{base_url}} instead of the
full address. If you later deploy the API to a server, you only need to update the
variable in one place.

### Sending a POST request

1. Click "New Request" inside your collection
2. Set the method dropdown to POST
3. Enter the URL: {{base_url}}/api/courses
4. Click the "Body" tab
5. Select "raw" and choose "JSON" from the dropdown on the right
6. Paste your JSON into the text area
7. Click Send

### Sending a GET request

1. Set the method to GET
2. Enter the URL: {{base_url}}/api/courses
3. Click Send (no body needed for GET requests)

### Recommended test order

When testing the API for the first time, follow this sequence:

1. POST to create two or three courses
2. GET all courses to confirm they were saved
3. GET a single course by ID
4. GET stats to see the progress summary
5. GET search with a keyword that matches one of your courses
6. PUT to update the status of one course to "In Progress"
7. GET all courses again to confirm the update was saved
8. DELETE one course
9. GET all courses a final time to confirm the deletion

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"

Flask is not installed. Run:
```
pip install -r requirements.txt
```
If that does not work, try:
```
pip3 install flask
```

---

### "Address already in use"

Another process is already using port 5000. Either stop the other process or change
the port in app.py. Find this line at the bottom of the file:

```python
app.run(debug=True)
```

Change it to:

```python
app.run(debug=True, port=5001)
```

Then use port 5001 in all your Postman URLs.

---

### Postman returns "Could not get any response"

The Flask server is not running. Go back to your terminal and run:
```
python app.py
```
Make sure you see "Running on http://127.0.0.1:5000" before sending requests.

---

### POST returns 400 Bad Request — "Failed to decode JSON"

The JSON in your request body contains a formatting error. Common causes:

- A trailing comma after the last field (JSON does not allow trailing commas)
- Mismatched or missing quotation marks
- Single quotes used instead of double quotes (JSON requires double quotes)

In Postman, confirm the Body tab is set to "raw" with "JSON" selected in the
dropdown, not "Text".

---

### PUT returns 400 Bad Request — "Status must be one of..."

The status value was not spelled exactly as required. Check the capitalisation.

Correct values:
```
"Not Started"
"In Progress"
"Completed"
```

Common mistakes: "not started", "In-Progress", "complete", "COMPLETED"

---

### Changes are not saved between requests

This usually means two copies of the server are running and Postman is talking to
one while you are checking the file from another. Stop all terminal sessions
running app.py and start fresh with a single instance.

---

### GET /api/courses/stats returns all zeros after adding courses

If you ran seed_data.py after already adding courses, the seed script overwrites
courses.json and replaces your data with the five sample courses. The seed script
is only intended to be run once before starting the server for the first time.

---

### The courses.json file was accidentally deleted

The file will be recreated automatically the next time you successfully add a course
using POST. Any data that was in the file before deletion cannot be recovered.