"""CLI command handlers for Todo CLI application."""

import shlex
import sys
from typing import TextIO

from src.models import TaskNotFoundError, ValidationError
from src.services import TaskService


def parse_command(input_line: str) -> tuple[str, list[str]]:
    """Parse a command line into command and arguments.

    Handles quoted strings for multi-word arguments.

    Args:
        input_line: The raw input line from the user.

    Returns:
        A tuple of (command, list_of_args).
    """
    input_line = input_line.strip()
    if not input_line:
        return "", []

    try:
        parts = shlex.split(input_line)
    except ValueError:
        # Handle unclosed quotes
        parts = input_line.split()

    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]
    return command, args


def handle_add(
    args: list[str], service: TaskService, stdout: TextIO = sys.stdout
) -> None:
    """Handle the 'add' command.

    Args:
        args: Command arguments [title, optional description].
        service: The TaskService instance.
        stdout: Output stream for success messages.
    """
    if not args:
        print("Error: Usage: add <title> [description]", file=sys.stderr)
        return

    title = args[0]
    description = args[1] if len(args) > 1 else ""

    try:
        task = service.add_task(title, description)
        print(f"Task created: {task.id} - {task.title}", file=stdout)
    except ValidationError as e:
        print(f"Error: {e}", file=sys.stderr)


def handle_list(service: TaskService, stdout: TextIO = sys.stdout) -> None:
    """Handle the 'list' command.

    Args:
        service: The TaskService instance.
        stdout: Output stream for task list.
    """
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found.", file=stdout)
        return

    # Print header
    print(f"{'ID':<4} {'Status':<8} {'Title':<20} {'Description'}", file=stdout)
    print(f"{'--':<4} {'------':<8} {'-----':<20} {'-----------'}", file=stdout)

    # Print each task
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{task.id:<4} {status:<8} {task.title:<20} {task.description}", file=stdout)


def handle_update(
    args: list[str], service: TaskService, stdout: TextIO = sys.stdout
) -> None:
    """Handle the 'update' command.

    Args:
        args: Command arguments [id, field, value].
        service: The TaskService instance.
        stdout: Output stream for success messages.
    """
    if len(args) < 3:
        print("Error: Usage: update <id> <field> <value>", file=sys.stderr)
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Invalid task ID", file=sys.stderr)
        return

    field = args[1].lower()
    value = args[2]

    try:
        if field == "title":
            service.update_task(task_id, title=value)
        elif field == "description":
            service.update_task(task_id, description=value)
        else:
            print(
                f"Error: Unknown field '{field}'. Use 'title' or 'description'",
                file=sys.stderr,
            )
            return
        print(f"Task {task_id} updated.", file=stdout)
    except TaskNotFoundError:
        print(f"Error: Task {task_id} not found", file=sys.stderr)
    except ValidationError as e:
        print(f"Error: {e}", file=sys.stderr)


def handle_delete(
    args: list[str], service: TaskService, stdout: TextIO = sys.stdout
) -> None:
    """Handle the 'delete' command.

    Args:
        args: Command arguments [id].
        service: The TaskService instance.
        stdout: Output stream for success messages.
    """
    if not args:
        print("Error: Usage: delete <id>", file=sys.stderr)
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Invalid task ID", file=sys.stderr)
        return

    try:
        service.delete_task(task_id)
        print(f"Task {task_id} deleted.", file=stdout)
    except TaskNotFoundError:
        print(f"Error: Task {task_id} not found", file=sys.stderr)


def handle_complete(
    args: list[str], service: TaskService, stdout: TextIO = sys.stdout
) -> None:
    """Handle the 'complete' command.

    Args:
        args: Command arguments [id].
        service: The TaskService instance.
        stdout: Output stream for success messages.
    """
    if not args:
        print("Error: Usage: complete <id>", file=sys.stderr)
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Invalid task ID", file=sys.stderr)
        return

    try:
        service.mark_complete(task_id)
        print(f"Task {task_id} marked as complete.", file=stdout)
    except TaskNotFoundError:
        print(f"Error: Task {task_id} not found", file=sys.stderr)


def handle_incomplete(
    args: list[str], service: TaskService, stdout: TextIO = sys.stdout
) -> None:
    """Handle the 'incomplete' command.

    Args:
        args: Command arguments [id].
        service: The TaskService instance.
        stdout: Output stream for success messages.
    """
    if not args:
        print("Error: Usage: incomplete <id>", file=sys.stderr)
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Invalid task ID", file=sys.stderr)
        return

    try:
        service.mark_incomplete(task_id)
        print(f"Task {task_id} marked as incomplete.", file=stdout)
    except TaskNotFoundError:
        print(f"Error: Task {task_id} not found", file=sys.stderr)


def handle_help(stdout: TextIO = sys.stdout) -> None:
    """Handle the 'help' command.

    Args:
        stdout: Output stream for help text.
    """
    help_text = """Todo CLI - Available Commands:

  add <title> [description]    Add a new task
  list                         Show all tasks
  update <id> <field> <value>  Update task title or description
  delete <id>                  Delete a task
  complete <id>                Mark task as complete
  incomplete <id>              Mark task as incomplete
  help                         Show this help message
  exit                         Exit the application

Examples:
  add "Buy milk"
  add "Write report" "Due Friday"
  update 1 title "Buy groceries"
  complete 1"""
    print(help_text, file=stdout)


def handle_unknown(command: str, stderr: TextIO = sys.stderr) -> None:
    """Handle an unknown command.

    Args:
        command: The unrecognized command.
        stderr: Output stream for error messages.
    """
    print(
        f"Error: Unknown command '{command}'. Type 'help' for available commands.",
        file=stderr,
    )


def run_cli(
    service: TaskService,
    stdin: TextIO = sys.stdin,
    stdout: TextIO = sys.stdout,
) -> None:
    """Run the interactive CLI loop.

    Args:
        service: The TaskService instance.
        stdin: Input stream for reading commands.
        stdout: Output stream for prompts and messages.
    """
    print("Todo CLI - Type 'help' for available commands", file=stdout)

    while True:
        try:
            print("> ", end="", file=stdout, flush=True)
            line = stdin.readline()

            # Handle EOF (Ctrl+D)
            if not line:
                print("\nGoodbye!", file=stdout)
                break

            command, args = parse_command(line)

            if not command:
                continue

            if command in ("exit", "quit", "q"):
                print("Goodbye!", file=stdout)
                break
            elif command == "add":
                handle_add(args, service, stdout)
            elif command == "list":
                handle_list(service, stdout)
            elif command == "update":
                handle_update(args, service, stdout)
            elif command == "delete":
                handle_delete(args, service, stdout)
            elif command == "complete":
                handle_complete(args, service, stdout)
            elif command == "incomplete":
                handle_incomplete(args, service, stdout)
            elif command == "help":
                handle_help(stdout)
            else:
                handle_unknown(command)

        except KeyboardInterrupt:
            print("\nGoodbye!", file=stdout)
            break
