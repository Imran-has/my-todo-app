"""Main entry point for Todo CLI application."""

import sys

from src.cli import run_cli
from src.services import TaskService


def main() -> int:
    """Run the Todo CLI application.

    Returns:
        Exit code (0 for success).
    """
    service = TaskService()

    try:
        run_cli(service)
    except KeyboardInterrupt:
        print("\nGoodbye!")

    return 0


if __name__ == "__main__":
    sys.exit(main())
