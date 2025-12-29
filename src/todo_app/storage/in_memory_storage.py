"""
In-Memory Storage for Todo Application
"""
from typing import Dict, List, Optional
from todo_app.models.task import Task


class InMemoryStorage:
    """
    In-memory storage implementation for tasks.
    Stores tasks in a dictionary with task ID as the key.
    """
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def create_task(self, task: Task) -> Task:
        """
        Create a new task with a unique ID.

        Args:
            task: The task to create (without an ID or with ID as 0)

        Returns:
            The created task with a unique ID assigned
        """
        # Assign a unique ID to the task
        task.id = self._next_id
        self._next_id += 1

        # Store the task
        self._tasks[task.id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            A list of all tasks
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, updated_task: Task) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: The ID of the task to update
            updated_task: The updated task object

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None

        # Preserve the original ID
        updated_task.id = task_id
        self._tasks[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def clear_all_tasks(self):
        """
        Clear all tasks from storage.
        """
        self._tasks.clear()