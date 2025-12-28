"""Custom exceptions for Todo CLI application."""


class TaskNotFoundError(Exception):
    """Raised when a task with the specified ID does not exist."""

    def __init__(self, task_id: int) -> None:
        """Initialize with the task ID that was not found."""
        self.task_id = task_id
        super().__init__(f"Task {task_id} not found")


class ValidationError(Exception):
    """Raised when input validation fails."""

    def __init__(self, message: str) -> None:
        """Initialize with the validation error message."""
        super().__init__(message)
