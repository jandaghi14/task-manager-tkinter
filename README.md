# Task Management Application

A simple desktop application for managing tasks built with Python and Tkinter.

## Requirements

- Python 3.x
- tkinter (usually comes with Python)
- sqlite3 (usually comes with Python)

## Files

- Main application file (with Tkinter GUI)
- database.py (handles all database operations)
- main_database.db (created automatically)

## Installation

1. Make sure Python is installed on your system
2. Place both Python files in the same directory
3. Run the main application file

## Features

- Create new tasks with title, duration, start date, and assignment
- Update existing tasks
- Delete tasks
- Search tasks by title or assignee
- Load all tasks from database
- Data persists in SQLite database

## Usage

### Create Task
1. Click "Create Task" button
2. Fill in the fields:
   - Title (required)
   - Duration in hours (must be a number)
   - Start Date (format: DD-MM-YYYY, example: 31-08-2026)
   - Assign to (person name)
3. Click "Submit"

### Update Task
1. Select a task from the table
2. Click "Update Task" button
3. Modify the fields as needed
4. Click "Submit"

### Delete Task
1. Select a task from the table
2. Click "Delete Task" button
3. Confirm deletion

### Search Task
1. Enter search term in the search box
2. Click "Search" button
3. Matching tasks will be highlighted

### Load Database
Click "Load DB" button to refresh the table with all tasks from database

## Date Format

All dates must be entered in DD-MM-YYYY format (example: 31-08-2026)

## Database

The application uses SQLite database (main_database.db) with the following structure:

- id (auto-generated)
- title (unique)
- duration
- start_date_time
- assign_to

## Notes

- Task titles must be unique
- The database file is created automatically on first run
- All changes are saved immediately to the database