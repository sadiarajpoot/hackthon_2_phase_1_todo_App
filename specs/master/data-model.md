# Data Model for Phase I – In-Memory Python Console Todo Application

## Task Entity

### Fields
- **id**: Integer, auto-generated unique identifier for each task
- **title**: String (required), the main name or subject of the task
- **description**: String (optional), additional details about the task
- **completed**: Boolean, indicates whether the task is completed (default: false)

### Validation Rules
- Title must not be empty or null
- ID must be unique within the application session
- ID is auto-generated as a sequential integer starting from 1

### State Transitions
- New task: completed = false (default)
- Task marked complete: completed = true
- Task marked incomplete: completed = false

## In-Memory Storage Model

### Data Structure
- Collection of Task entities stored in a Python list or dictionary
- Dictionary approach: {task_id: Task_object} for efficient lookups by ID
- Sequential ID generation using a counter that increments with each new task

### Operations Support
- Create: Add new Task to collection with auto-generated ID
- Read: Retrieve Task by ID or get all Tasks
- Update: Modify existing Task properties (title, description, completed status)
- Delete: Remove Task from collection by ID

## Relationships
- No relationships needed as this is a single-entity application
- Each Task is independent and self-contained