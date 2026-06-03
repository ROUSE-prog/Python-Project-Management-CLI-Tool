# Python Project Management CLI Tool

## Project Overview

This is a command-line project management application built with Python. It uses object-oriented programming, inheritance, JSON file persistence, command-line arguments, validation, and automated testing.

The app allows users to create users, projects, and tasks from the terminal.

## Features

- Add users
- List users
- Add projects
- List projects
- Add tasks
- List tasks
- Mark tasks as complete
- Save data to JSON files
- Load existing data from JSON files
- Validate user input with `@property`
- Use inheritance with `Person -> User`
- Use `__repr__` and `__str__`
- Use the external package `rich` for styled CLI output
- Includes pytest tests

## Technologies Used

- Python
- argparse
- JSON
- Rich
- Pytest

## Project Structure

```txt
python-project-management-cli/
├── main.py
├── requirements.txt
├── README.md
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── utils/
│   ├── __init__.py
│   ├── file_handler.py
│   └── validators.py
└── tests/
    ├── __init__.py
    ├── test_user.py
    ├── test_project.py
    ├── test_task.py
    ├── test_file_handler.py
    └── test_cli.py
```

## Installation

```bash
pip install -r requirements.txt
```

## CLI Commands

### Add a User

```bash
python main.py add-user --name "Steven" --email "steven@example.com"
```

### List Users

```bash
python main.py list-users
```

### Add a Project

```bash
python main.py add-project --title "CLI App" --description "Build a project management CLI" --due-date "2026-06-10" --owner "Steven"
```

### List Projects

```bash
python main.py list-projects
```

### Add a Task

```bash
python main.py add-task --title "Write tests" --assigned-to "Steven" --project "CLI App"
```

### List Tasks

```bash
python main.py list-tasks
```

### Complete a Task

```bash
python main.py complete-task --title "Write tests"
```

## Run Tests

```bash
PYTHONPATH=. pytest
```

Expected result:

```txt
7 passed
```

## Rubric Checklist

- OOP classes
- Inheritance
- `@property` and setter validation
- `__repr__`
- `__str__`
- CLI with argparse
- JSON persistence
- Error handling with try/except
- External package
- Unit tests
- README
- requirements.txt
- Organized file structure

## Known Issues

This app uses simple JSON files instead of a database. It is best for learning OOP, CLI tools, and basic persistence.

## Future Improvements
- Add due date validation
- Add project-task relationships
- Add user lookup by email
