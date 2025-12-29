# Phase I – In-Memory Python Console Todo Application

A simple, lightweight console-based todo application that operates entirely in memory with a menu-driven CLI interface.

## Features

- Add new tasks with title and description
- View all tasks with ID, title, description, and completion status
- Update existing tasks by ID
- Delete tasks by ID
- Mark tasks as complete or incomplete
- Console-based menu-driven interface

## Requirements

- Python 3.13 or higher
- UV package manager

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:

```bash
uv sync
```

## Running the Application

Execute the main application file:

```bash
uv run python src/main.py
```

## Usage

The application provides a menu-driven interface with the following options:

1. **Add Task**: Create a new task with a title and optional description
2. **View Tasks**: Display all tasks with their completion status
3. **Update Task**: Modify an existing task's title or description
4. **Delete Task**: Remove a task by its ID
5. **Mark Task Complete/Incomplete**: Toggle a task's completion status
6. **Exit**: Close the application

## Project Structure

```
src/
├── todo_app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task entity and data model
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py  # Business logic for task operations
│   ├── storage/
│   │   ├── __init__.py
│   │   └── in_memory_storage.py  # In-memory task storage
│   └── cli/
│       ├── __init__.py
│       └── menu.py          # CLI interface and menu logic
├── main.py                  # Application entry point
└── pyproject.toml           # UV configuration
```

## Architecture

The application follows a clean architecture pattern with distinct layers:

- **Models**: Define the data structures (Task entity)
- **Services**: Contain business logic for task operations
- **Storage**: Handle data persistence (in-memory only)
- **CLI**: Provide user interface and menu logic

## Design Principles

- In-memory storage only (no persistence beyond runtime)
- Console-based UI with clear prompts and confirmations
- Clear separation of concerns between UI, business logic, data model, and storage
- Graceful handling of invalid input and edge cases