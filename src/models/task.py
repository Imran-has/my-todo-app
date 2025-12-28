"""Task model for Todo CLI application."""

from dataclasses import dataclass, field


@dataclass
class Task:
    """Represents a work item to be tracked.

    Attributes:
        id: Unique numeric identifier (auto-generated).
        title: Short description of the task (required).
        description: Detailed information about the task (optional).
        completed: Whether the task has been completed (default: False).
    """

    id: int
    title: str
    description: str = ""
    completed: bool = field(default=False)
