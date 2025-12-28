# Quickstart Guide: Todo CLI Application

**Feature**: 001-todo-cli
**Date**: 2025-12-11

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd my-todo-app
   ```

2. Set up the environment with UV:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e .
   ```

3. Run the application:
   ```bash
   python -m src.main
   ```

## Basic Usage

### Starting the Application

```bash
$ python -m src.main
Todo CLI - Type 'help' for available commands
>
```

### Adding Tasks

```bash
> add "Buy groceries"
Task created: 1 - Buy groceries

> add "Write report" "Q4 financial summary for the board"
Task created: 2 - Write report
```

### Viewing Tasks

```bash
> list
ID  Status      Title           Description
--  ------      -----           -----------
1   [ ]         Buy groceries
2   [ ]         Write report    Q4 financial summary for the board
```

### Completing Tasks

```bash
> complete 1
Task 1 marked as complete.

> list
ID  Status      Title           Description
--  ------      -----           -----------
1   [x]         Buy groceries
2   [ ]         Write report    Q4 financial summary for the board
```

### Updating Tasks

```bash
> update 1 title "Buy groceries and snacks"
Task 1 updated.

> update 2 description "Due next Friday"
Task 2 updated.
```

### Deleting Tasks

```bash
> delete 1
Task 1 deleted.

> list
ID  Status      Title           Description
--  ------      -----           -----------
2   [ ]         Write report    Due next Friday
```

### Getting Help

```bash
> help
Todo CLI - Available Commands:

  add <title> [description]    Add a new task
  list                         Show all tasks
  update <id> <field> <value>  Update task title or description
  delete <id>                  Delete a task
  complete <id>                Mark task as complete
  incomplete <id>              Mark task as incomplete
  help                         Show this help message
  exit                         Exit the application
```

### Exiting

```bash
> exit
Goodbye!
```

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src --cov-report=term-missing

# Run only unit tests
uv run pytest tests/unit/

# Run only integration tests
uv run pytest tests/integration/
```

## Project Structure

```
my-todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── models/
│   │   └── task.py          # Task dataclass
│   ├── services/
│   │   └── task_service.py  # Business logic
│   └── cli/
│       └── handlers.py      # CLI commands
├── tests/
│   ├── unit/
│   │   └── test_task_service.py
│   └── integration/
│       └── test_cli.py
└── pyproject.toml
```

## Common Workflows

### Daily Task Management

```bash
# Start your day - see what's pending
> list

# Add new tasks as they come up
> add "Review PR #123"
> add "Team standup" "10am in room 301"

# Complete tasks as you finish them
> complete 1

# End of day - check progress
> list
```

### Fixing Mistakes

```bash
# Typo in title? Update it
> update 1 title "Review PR #124"

# Added wrong task? Delete it
> delete 3

# Marked complete by accident? Mark incomplete
> incomplete 2
```

## Troubleshooting

### "Command not found" Error

Make sure you're in the virtual environment:
```bash
source .venv/bin/activate
```

### "Task not found" Error

Check the task ID with `list` command. IDs are assigned sequentially and don't change.

### Data Lost After Restart

This is expected behavior. Phase I stores data in-memory only. Data is lost when you exit the application.

## Limitations (Phase I)

- No data persistence between sessions
- No search or filter functionality
- No task priorities or due dates
- Single user only
