"""Shared pytest fixtures for Todo CLI tests."""

import pytest

from src.services.task_service import TaskService


@pytest.fixture
def task_service() -> TaskService:
    """Provide a fresh TaskService instance for each test."""
    return TaskService()
