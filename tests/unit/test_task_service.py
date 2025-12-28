"""Unit tests for TaskService."""

import pytest

from src.models import Task, TaskNotFoundError, ValidationError
from src.services import TaskService


class TestAddTask:
    """Tests for add_task() method - User Story 1."""

    def test_add_task_with_title_and_description(
        self, task_service: TaskService
    ) -> None:
        """T018: Test adding a task with both title and description."""
        task = task_service.add_task("Buy groceries", "Milk, bread, eggs")

        assert isinstance(task, Task)
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, bread, eggs"
        assert task.completed is False

    def test_add_task_with_title_only(self, task_service: TaskService) -> None:
        """T019: Test adding a task with title only (empty description)."""
        task = task_service.add_task("Call mom")

        assert task.id == 1
        assert task.title == "Call mom"
        assert task.description == ""
        assert task.completed is False

    def test_add_task_empty_title_raises_validation_error(
        self, task_service: TaskService
    ) -> None:
        """T020: Test that empty title raises ValidationError."""
        with pytest.raises(ValidationError, match="Title is required"):
            task_service.add_task("")

    def test_add_task_whitespace_title_raises_validation_error(
        self, task_service: TaskService
    ) -> None:
        """T020: Test that whitespace-only title raises ValidationError."""
        with pytest.raises(ValidationError, match="Title is required"):
            task_service.add_task("   ")

    def test_add_task_returns_sequential_ids(self, task_service: TaskService) -> None:
        """T021: Test that tasks get auto-generated sequential IDs."""
        task1 = task_service.add_task("First task")
        task2 = task_service.add_task("Second task")
        task3 = task_service.add_task("Third task")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3


class TestGetAllTasks:
    """Tests for get_all_tasks() method - User Story 2."""

    def test_get_all_tasks_empty_list(self, task_service: TaskService) -> None:
        """T026: Test that get_all_tasks returns empty list when no tasks."""
        tasks = task_service.get_all_tasks()

        assert tasks == []
        assert isinstance(tasks, list)

    def test_get_all_tasks_returns_all_tasks(self, task_service: TaskService) -> None:
        """T027: Test that get_all_tasks returns all tasks."""
        task_service.add_task("Task 1", "Description 1")
        task_service.add_task("Task 2", "Description 2")
        task_service.add_task("Task 3")

        tasks = task_service.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
        assert tasks[2].title == "Task 3"


class TestGetTaskById:
    """Tests for get_task_by_id() method - User Story 2."""

    def test_get_task_by_id_returns_correct_task(
        self, task_service: TaskService
    ) -> None:
        """T028: Test that get_task_by_id returns the correct task."""
        task_service.add_task("First")
        task_service.add_task("Second")
        task_service.add_task("Third")

        task = task_service.get_task_by_id(2)

        assert task.id == 2
        assert task.title == "Second"

    def test_get_task_by_id_invalid_id_raises_error(
        self, task_service: TaskService
    ) -> None:
        """T029: Test that invalid ID raises TaskNotFoundError."""
        task_service.add_task("Only task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            task_service.get_task_by_id(999)

        assert exc_info.value.task_id == 999


class TestUpdateTask:
    """Tests for update_task() method - User Story 3."""

    def test_update_task_changes_title(self, task_service: TaskService) -> None:
        """T033: Test that update_task can change the title."""
        task_service.add_task("Original title", "Description")

        updated = task_service.update_task(1, title="New title")

        assert updated.title == "New title"
        assert updated.description == "Description"  # unchanged

    def test_update_task_changes_description(self, task_service: TaskService) -> None:
        """T034: Test that update_task can change the description."""
        task_service.add_task("Title", "Original description")

        updated = task_service.update_task(1, description="New description")

        assert updated.title == "Title"  # unchanged
        assert updated.description == "New description"

    def test_update_task_invalid_id_raises_error(
        self, task_service: TaskService
    ) -> None:
        """T035: Test that updating non-existent task raises TaskNotFoundError."""
        with pytest.raises(TaskNotFoundError):
            task_service.update_task(999, title="New title")

    def test_update_task_empty_title_raises_validation_error(
        self, task_service: TaskService
    ) -> None:
        """T036: Test that empty title in update raises ValidationError."""
        task_service.add_task("Original title")

        with pytest.raises(ValidationError, match="Title cannot be empty"):
            task_service.update_task(1, title="")


class TestDeleteTask:
    """Tests for delete_task() method - User Story 4."""

    def test_delete_task_removes_from_list(self, task_service: TaskService) -> None:
        """T040: Test that delete_task removes the task from the list."""
        task_service.add_task("Task to keep")
        task_service.add_task("Task to delete")
        task_service.add_task("Another to keep")

        task_service.delete_task(2)
        tasks = task_service.get_all_tasks()

        assert len(tasks) == 2
        assert all(t.id != 2 for t in tasks)

    def test_delete_task_invalid_id_raises_error(
        self, task_service: TaskService
    ) -> None:
        """T041: Test that deleting non-existent task raises TaskNotFoundError."""
        task_service.add_task("Only task")

        with pytest.raises(TaskNotFoundError):
            task_service.delete_task(999)


class TestMarkComplete:
    """Tests for mark_complete() method - User Story 5."""

    def test_mark_complete_sets_completed_true(
        self, task_service: TaskService
    ) -> None:
        """T044: Test that mark_complete sets completed=True."""
        task_service.add_task("Task to complete")

        task = task_service.mark_complete(1)

        assert task.completed is True

    def test_mark_complete_invalid_id_raises_error(
        self, task_service: TaskService
    ) -> None:
        """T046: Test that marking non-existent task raises TaskNotFoundError."""
        with pytest.raises(TaskNotFoundError):
            task_service.mark_complete(999)


class TestMarkIncomplete:
    """Tests for mark_incomplete() method - User Story 5."""

    def test_mark_incomplete_sets_completed_false(
        self, task_service: TaskService
    ) -> None:
        """T045: Test that mark_incomplete sets completed=False."""
        task_service.add_task("Task")
        task_service.mark_complete(1)  # First complete it

        task = task_service.mark_incomplete(1)

        assert task.completed is False

    def test_mark_incomplete_invalid_id_raises_error(
        self, task_service: TaskService
    ) -> None:
        """T047: Test that marking non-existent task raises TaskNotFoundError."""
        with pytest.raises(TaskNotFoundError):
            task_service.mark_incomplete(999)
