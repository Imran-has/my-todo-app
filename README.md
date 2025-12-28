# Todo CLI Application (Phase I)

A simple command-line todo application with in-memory storage.

## Installation

```bash
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Usage

```bash
python -m src.main
```

## Commands

- `add <title> [description]` - Add a new task
- `list` - Show all tasks
- `update <id> <field> <value>` - Update task title or description
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show help message
- `exit` - Exit the application

## Development

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run linter
ruff check src tests

# Run type checker
mypy src
```
