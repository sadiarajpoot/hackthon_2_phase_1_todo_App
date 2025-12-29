# Quickstart Guide for Phase I – In-Memory Python Console Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager installed

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Running the Application
1. Execute the main application file:
   ```bash
   uv run python src/main.py
   ```

## Basic Usage
1. The application will display a menu with available options
2. Follow the on-screen prompts to interact with the todo list
3. Available operations include:
   - Add a new task
   - View all tasks
   - Update an existing task
   - Delete a task
   - Mark a task as complete/incomplete

## Development
- Run tests: `uv run pytest`
- Run the application in development mode: `uv run python src/main.py`

## Project Structure
- `src/todo_app/` - Main application source code
- `src/todo_app/models/` - Data models (Task entity)
- `src/todo_app/services/` - Business logic (Task service)
- `src/todo_app/storage/` - In-memory storage implementation
- `src/todo_app/cli/` - Command-line interface
- `tests/` - Unit and integration tests