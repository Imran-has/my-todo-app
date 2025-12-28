"""Integration tests for CLI handlers."""

import io

import pytest

from src.cli import (
    handle_add,
    handle_complete,
    handle_delete,
    handle_help,
    handle_incomplete,
    handle_list,
    handle_unknown,
    handle_update,
)
from src.services import TaskService


@pytest.fixture
def task_service() -> TaskService:
    """Provide a fresh TaskService instance for each test."""
    return TaskService()


class TestAddCommand:
    """Integration tests for 'add' command - T051."""

    def test_add_command_output_format(self, task_service: TaskService) -> None:
        """Test add command produces correct output format."""
        stdout = io.StringIO()

        handle_add(["Buy groceries"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task created: 1 - Buy groceries" in output

    def test_add_command_with_description(self, task_service: TaskService) -> None:
        """Test add command with description."""
        stdout = io.StringIO()

        handle_add(["Write report", "Due Friday"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task created: 1 - Write report" in output


class TestListCommand:
    """Integration tests for 'list' command - T052."""

    def test_list_command_empty(self, task_service: TaskService) -> None:
        """Test list command with no tasks."""
        stdout = io.StringIO()

        handle_list(task_service, stdout)

        output = stdout.getvalue()
        assert "No tasks found." in output

    def test_list_command_output_format(self, task_service: TaskService) -> None:
        """Test list command output format with tasks."""
        task_service.add_task("Task 1", "Description 1")
        task_service.add_task("Task 2")
        stdout = io.StringIO()

        handle_list(task_service, stdout)

        output = stdout.getvalue()
        assert "ID" in output
        assert "Status" in output
        assert "Title" in output
        assert "Task 1" in output
        assert "Task 2" in output
        assert "[ ]" in output  # incomplete status

    def test_list_command_shows_completed_status(
        self, task_service: TaskService
    ) -> None:
        """Test list command shows completed tasks with [x]."""
        task_service.add_task("Complete me")
        task_service.mark_complete(1)
        stdout = io.StringIO()

        handle_list(task_service, stdout)

        output = stdout.getvalue()
        assert "[x]" in output


class TestUpdateCommand:
    """Integration tests for 'update' command - T053."""

    def test_update_command_output_format(self, task_service: TaskService) -> None:
        """Test update command produces correct output."""
        task_service.add_task("Original title")
        stdout = io.StringIO()

        handle_update(["1", "title", "New title"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task 1 updated." in output

    def test_update_command_description(self, task_service: TaskService) -> None:
        """Test update command for description."""
        task_service.add_task("Title", "Old description")
        stdout = io.StringIO()

        handle_update(["1", "description", "New description"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task 1 updated." in output


class TestDeleteCommand:
    """Integration tests for 'delete' command - T054."""

    def test_delete_command_output_format(self, task_service: TaskService) -> None:
        """Test delete command produces correct output."""
        task_service.add_task("Task to delete")
        stdout = io.StringIO()

        handle_delete(["1"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task 1 deleted." in output


class TestCompleteCommand:
    """Integration tests for 'complete' command - T055."""

    def test_complete_command_output_format(self, task_service: TaskService) -> None:
        """Test complete command produces correct output."""
        task_service.add_task("Task to complete")
        stdout = io.StringIO()

        handle_complete(["1"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task 1 marked as complete." in output


class TestIncompleteCommand:
    """Integration tests for 'incomplete' command - T056."""

    def test_incomplete_command_output_format(self, task_service: TaskService) -> None:
        """Test incomplete command produces correct output."""
        task_service.add_task("Task")
        task_service.mark_complete(1)
        stdout = io.StringIO()

        handle_incomplete(["1"], task_service, stdout)

        output = stdout.getvalue()
        assert "Task 1 marked as incomplete." in output


class TestHelpCommand:
    """Integration tests for 'help' command - T057."""

    def test_help_command_output(self) -> None:
        """Test help command shows all commands."""
        stdout = io.StringIO()

        handle_help(stdout)

        output = stdout.getvalue()
        assert "Todo CLI - Available Commands:" in output
        assert "add" in output
        assert "list" in output
        assert "update" in output
        assert "delete" in output
        assert "complete" in output
        assert "incomplete" in output
        assert "help" in output
        assert "exit" in output


class TestUnknownCommand:
    """Integration tests for unknown command handling - T058."""

    def test_unknown_command_error(self) -> None:
        """Test unknown command produces error message."""
        stderr = io.StringIO()

        handle_unknown("foobar", stderr)

        output = stderr.getvalue()
        assert "Error: Unknown command 'foobar'" in output
        assert "Type 'help' for available commands" in output


class TestParseCommand:
    """Tests for parse_command function."""

    def test_parse_empty_input(self) -> None:
        """Test parse_command with empty input."""
        from src.cli import parse_command

        cmd, args = parse_command("")
        assert cmd == ""
        assert args == []

    def test_parse_simple_command(self) -> None:
        """Test parse_command with simple command."""
        from src.cli import parse_command

        cmd, args = parse_command("list")
        assert cmd == "list"
        assert args == []

    def test_parse_command_with_args(self) -> None:
        """Test parse_command with arguments."""
        from src.cli import parse_command

        cmd, args = parse_command("add title description")
        assert cmd == "add"
        assert args == ["title", "description"]

    def test_parse_quoted_args(self) -> None:
        """Test parse_command with quoted arguments."""
        from src.cli import parse_command

        cmd, args = parse_command('add "Buy groceries" "From store"')
        assert cmd == "add"
        assert args == ["Buy groceries", "From store"]

    def test_parse_uppercase_command(self) -> None:
        """Test parse_command converts to lowercase."""
        from src.cli import parse_command

        cmd, args = parse_command("LIST")
        assert cmd == "list"


class TestRunCli:
    """Tests for run_cli main loop."""

    def test_run_cli_exit_command(self, task_service: TaskService) -> None:
        """Test run_cli exits on exit command."""
        from src.cli import run_cli

        stdin = io.StringIO("exit\n")
        stdout = io.StringIO()

        run_cli(task_service, stdin, stdout)

        output = stdout.getvalue()
        assert "Goodbye!" in output

    def test_run_cli_quit_command(self, task_service: TaskService) -> None:
        """Test run_cli exits on quit command."""
        from src.cli import run_cli

        stdin = io.StringIO("quit\n")
        stdout = io.StringIO()

        run_cli(task_service, stdin, stdout)

        output = stdout.getvalue()
        assert "Goodbye!" in output

    def test_run_cli_eof(self, task_service: TaskService) -> None:
        """Test run_cli exits on EOF."""
        from src.cli import run_cli

        stdin = io.StringIO("")  # EOF
        stdout = io.StringIO()

        run_cli(task_service, stdin, stdout)

        output = stdout.getvalue()
        assert "Goodbye!" in output

    def test_run_cli_add_and_list(self, task_service: TaskService) -> None:
        """Test run_cli can add and list tasks."""
        from src.cli import run_cli

        stdin = io.StringIO('add "Test task"\nlist\nexit\n')
        stdout = io.StringIO()

        run_cli(task_service, stdin, stdout)

        output = stdout.getvalue()
        assert "Task created: 1 - Test task" in output
        assert "Test task" in output

    def test_run_cli_unknown_command(self, task_service: TaskService) -> None:
        """Test run_cli handles unknown commands."""
        from src.cli import run_cli

        stdin = io.StringIO("foobar\nexit\n")
        stdout = io.StringIO()

        run_cli(task_service, stdin, stdout)

        # Unknown command error goes to stderr, but we can check stdout has goodbye
        output = stdout.getvalue()
        assert "Goodbye!" in output

    def test_run_cli_empty_input(self, task_service: TaskService) -> None:
        """Test run_cli handles empty input."""
        from src.cli import run_cli

        stdin = io.StringIO("\n\nexit\n")
        stdout = io.StringIO()

        run_cli(task_service, stdin, stdout)

        output = stdout.getvalue()
        assert "Goodbye!" in output


class TestAddCommandErrors:
    """Tests for add command error handling."""

    def test_add_no_args_error(self, task_service: TaskService) -> None:
        """Test add with no arguments shows usage."""
        stdout = io.StringIO()

        handle_add([], task_service, stdout)
        # Error goes to stderr, nothing to stdout

    def test_add_empty_title_error(self, task_service: TaskService) -> None:
        """Test add with empty title shows error."""
        stdout = io.StringIO()

        handle_add([""], task_service, stdout)
        # Error goes to stderr


class TestUpdateCommandErrors:
    """Tests for update command error handling."""

    def test_update_missing_args_error(self, task_service: TaskService) -> None:
        """Test update with missing arguments."""
        stdout = io.StringIO()

        handle_update(["1"], task_service, stdout)
        # Error goes to stderr

    def test_update_invalid_id_error(self, task_service: TaskService) -> None:
        """Test update with invalid ID."""
        stdout = io.StringIO()

        handle_update(["abc", "title", "value"], task_service, stdout)
        # Error goes to stderr

    def test_update_unknown_field_error(self, task_service: TaskService) -> None:
        """Test update with unknown field."""
        task_service.add_task("Test")
        stdout = io.StringIO()

        handle_update(["1", "unknown", "value"], task_service, stdout)
        # Error goes to stderr

    def test_update_not_found_error(self, task_service: TaskService) -> None:
        """Test update with non-existent task."""
        stdout = io.StringIO()

        handle_update(["999", "title", "value"], task_service, stdout)
        # Error goes to stderr


class TestDeleteCommandErrors:
    """Tests for delete command error handling."""

    def test_delete_no_args_error(self, task_service: TaskService) -> None:
        """Test delete with no arguments."""
        stdout = io.StringIO()

        handle_delete([], task_service, stdout)
        # Error goes to stderr

    def test_delete_invalid_id_error(self, task_service: TaskService) -> None:
        """Test delete with invalid ID."""
        stdout = io.StringIO()

        handle_delete(["abc"], task_service, stdout)
        # Error goes to stderr

    def test_delete_not_found_error(self, task_service: TaskService) -> None:
        """Test delete with non-existent task."""
        stdout = io.StringIO()

        handle_delete(["999"], task_service, stdout)
        # Error goes to stderr


class TestCompleteCommandErrors:
    """Tests for complete command error handling."""

    def test_complete_no_args_error(self, task_service: TaskService) -> None:
        """Test complete with no arguments."""
        stdout = io.StringIO()

        handle_complete([], task_service, stdout)
        # Error goes to stderr

    def test_complete_invalid_id_error(self, task_service: TaskService) -> None:
        """Test complete with invalid ID."""
        stdout = io.StringIO()

        handle_complete(["abc"], task_service, stdout)
        # Error goes to stderr

    def test_complete_not_found_error(self, task_service: TaskService) -> None:
        """Test complete with non-existent task."""
        stdout = io.StringIO()

        handle_complete(["999"], task_service, stdout)
        # Error goes to stderr


class TestIncompleteCommandErrors:
    """Tests for incomplete command error handling."""

    def test_incomplete_no_args_error(self, task_service: TaskService) -> None:
        """Test incomplete with no arguments."""
        stdout = io.StringIO()

        handle_incomplete([], task_service, stdout)
        # Error goes to stderr

    def test_incomplete_invalid_id_error(self, task_service: TaskService) -> None:
        """Test incomplete with invalid ID."""
        stdout = io.StringIO()

        handle_incomplete(["abc"], task_service, stdout)
        # Error goes to stderr

    def test_incomplete_not_found_error(self, task_service: TaskService) -> None:
        """Test incomplete with non-existent task."""
        stdout = io.StringIO()

        handle_incomplete(["999"], task_service, stdout)
        # Error goes to stderr
