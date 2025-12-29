"""
Task Model for Todo Application
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single task in the todo list.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Description of the task (optional)
        completed: Completion status of the task (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")