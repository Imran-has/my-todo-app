"""Task service for Todo CLI application."""

from src.models import Task, TaskNotFoundError, ValidationError


class TaskService:
    """Service for managing tasks with in-memory storage.

    Provides CRUD operations for tasks stored in a Python list.
    IDs are auto-generated sequentially starting from 1.
    """

    def __init__(self) -> None:
        """Initialize the task service with empty storage."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task with the given title and description.

        Args:
            title: The task title (required, non-empty).
            description: The task description (optional).

        Returns:
            The newly created Task with auto-generated ID.

        Raises:
            ValidationError: If title is empty or whitespace-only.
        """
        if not title or not title.strip():
            raise ValidationError("Title is required")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description,
            completed=False,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            A copy of the task list.
        """
        return list(self._tasks)

    def get_task_by_id(self, task_id: int) -> Task:
        """Get a task by its ID.

        Args:
            task_id: The task ID to search for.

        Returns:
            The task with the given ID.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(task_id)

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update.
            title: New title (optional, if None keeps current).
            description: New description (optional, if None keeps current).

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
            ValidationError: If title is provided but empty.
        """
        task = self.get_task_by_id(task_id)

        if title is not None:
            if not title or not title.strip():
                raise ValidationError("Title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description

        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task_by_id(task_id)
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task_by_id(task_id)
        task.completed = False
        return task
