# Task Management Application

A desktop application for managing tasks with advanced filtering and status tracking, built with Python and Tkinter.

## Features

- ✅ Create, update, and delete tasks
- ✅ Task status tracking (Pending, Complete, Cancelled)
- ✅ Category organization
- ✅ Advanced search functionality
- ✅ Filter by status, duration, category, and assignee
- ✅ Statistics window with multiple filters
- ✅ Date validation and formatting
- ✅ SQLite database with automatic persistence

## Tech Stack

- **Python 3.x**
- **Tkinter** - GUI framework
- **SQLite3** - Database
- **Treeview** - Table display

## Installation

1. Clone the repository:
```bash
git clone https://github.com/jandaghi14/task-manager-tkinter.git
cd task-manager-tkinter
```

2. Run the application:
```bash
python main.py
```
(Replace `main.py` with your actual filename)

## Usage

### Create Task
1. Click "Create Task" button
2. Fill in the fields:
   - **Title** (required, must be unique)
   - **Duration** in hours (must be a number)
   - **Start Date** (format: DD-MM-YYYY, example: 31-01-2026)
   - **Assign to** (person name)
   - **Category** (project type)
3. Click "Submit"

### Update Task
1. Select a task from the table
2. Click "Update Task" button
3. Modify the fields as needed
4. Click "Submit"

### Change Status
1. Select a task from the table
2. Click "Change Status" button
3. Choose: Pending, Complete, or Cancel
4. Click "Submit"

### Search Tasks
- Enter search term (searches in title, assignee, or category)
- Click "Search" button
- Matching tasks will be highlighted

### Filter by Status
- Click "Pending Stats" to show only pending tasks
- Click "Complete Stats" to show only completed tasks
- Click "Cancel Stats" to show only cancelled tasks
- Click "Load DB" to show all tasks

### Statistics Window
1. Click "Statistics" button
2. Filter by:
   - **Duration** - Enter hours to find matching tasks
   - **Category** - Enter category name
   - **Assign to** - Enter assignee name

## Database Structure

SQLite database (`main_database.db`) with the following fields:

- **id** - Auto-generated unique identifier
- **title** - Task title (unique)
- **duration** - Task duration in hours
- **start_date_time** - Start date
- **assign_to** - Person assigned
- **category** - Task category
- **status** - Task status (pending/complete/cancel)

## Project Structure
```
task-manager-tkinter/
├── main.py              # Main GUI application
├── database.py          # Database operations
├── main_database.db     # SQLite database (auto-created)
├── .gitignore          # Git ignore file
└── README.md           # Documentation
```

## Technical Details

- **Error Handling**: Input validation with user-friendly error messages
- **Connection Management**: Proper database connection cleanup with finally blocks
- **Date Handling**: Automatic date format conversion and validation
- **UI Design**: Grid layout with responsive columns

## Notes

- Task titles must be unique
- Database file is created automatically on first run
- All changes are saved immediately to database
- Date format must be DD-MM-YYYY

## Author

**Ali Jandaghi**
- GitHub: [@jandaghi14](https://github.com/jandaghi14)
- LinkedIn: [Ali Jandaghi](https://linkedin.com/in/ali-jandaghi-9a3188b1)

## License

This project is open source and available under the MIT License.