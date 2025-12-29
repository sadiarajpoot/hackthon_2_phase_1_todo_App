"""
Task Service for Todo Application
"""
from typing import List, Optional
from todo_app.models.task import Task
from todo_app.storage.in_memory_storage import InMemoryStorage


class TaskService:
    """
    Business logic layer for task operations.
    Handles all task-related operations and validation.
    """
    def __init__(self, storage: InMemoryStorage):
        self.storage = storage

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task.

        Args:
            title: Title of the task (required)
            description: Description of the task (optional)

        Returns:
            The created task with a unique ID

        Raises:
            ValueError: If the title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        # Create a new task object
        task = Task(id=0, title=title.strip(), description=description, completed=False)

        # Store the task using the storage layer
        return self.storage.create_task(task)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self.storage.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            A list of all tasks
        """
        return self.storage.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: The ID of the task to update
            title: New title (optional, keeps existing if None)
            description: New description (optional, keeps existing if None)

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        existing_task = self.storage.get_task(task_id)
        if not existing_task:
            return None

        # Use existing values if new values are not provided
        updated_title = title if title is not None else existing_task.title
        updated_description = description if description is not None else existing_task.description

        # Create updated task object
        updated_task = Task(
            id=task_id,
            title=updated_title,
            description=updated_description,
            completed=existing_task.completed
        )

        # Update the task in storage
        return self.storage.update_task(task_id, updated_task)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist
        """
        return self.storage.delete_task(task_id)

    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to update

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        existing_task = self.storage.get_task(task_id)
        if not existing_task:
            return None

        # Create updated task with toggled completion status
        updated_task = Task(
            id=task_id,
            title=existing_task.title,
            description=existing_task.description,
            completed=not existing_task.completed
        )

        # Update the task in storage
        return self.storage.update_task(task_id, updated_task)