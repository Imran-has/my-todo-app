# CLI Command Contracts: Todo CLI Application (Phase I)

**Feature**: 001-todo-cli
**Date**: 2025-12-11
**Status**: Complete

## Overview

This document specifies the CLI command interface for the Todo application. All commands are executed in an interactive loop after launching the application.

## Command Summary

| Command | Description | Arguments |
|---------|-------------|-----------|
| `add` | Create a new task | title, [description] |
| `list` | Display all tasks | none |
| `update` | Modify a task | id, field, value |
| `delete` | Remove a task | id |
| `complete` | Mark task as done | id |
| `incomplete` | Mark task as not done | id |
| `help` | Show available commands | none |
| `exit` | Quit the application | none |

---

## Command Specifications

### `add` - Create Task

**Purpose**: Create a new task with title and optional description

**Input**:
```
add <title> [description]
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| title | Yes | Task title (required, non-empty) |
| description | No | Task description (defaults to empty) |

**Output** (stdout):
```
Task created: [ID] - <title>
```

**Errors** (stderr):
| Condition | Message |
|-----------|---------|
| Empty title | Error: Title is required |
| Missing arguments | Error: Usage: add <title> [description] |

**Examples**:
```
> add "Buy groceries"
Task created: 1 - Buy groceries

> add "Write report" "Q4 financial summary"
Task created: 2 - Write report

> add
Error: Usage: add <title> [description]
```

---

### `list` - View All Tasks

**Purpose**: Display all tasks with their details

**Input**:
```
list
```

**Arguments**: None

**Output** (stdout):
```
ID  Status      Title           Description
--  ------      -----           -----------
1   [ ]         Buy groceries   Milk, bread, eggs
2   [x]         Write report    Q4 summary
3   [ ]         Call mom
```

When no tasks exist:
```
No tasks found.
```

**Status Display**:
- `[ ]` = Incomplete
- `[x]` = Complete

**Errors**: None (empty list is valid state)

---

### `update` - Modify Task

**Purpose**: Update a task's title or description

**Input**:
```
update <id> title <new_title>
update <id> description <new_description>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| id | Yes | Task ID (positive integer) |
| field | Yes | Field to update: "title" or "description" |
| value | Yes | New value for the field |

**Output** (stdout):
```
Task <id> updated.
```

**Errors** (stderr):
| Condition | Message |
|-----------|---------|
| Task not found | Error: Task <id> not found |
| Invalid field | Error: Unknown field '<field>'. Use 'title' or 'description' |
| Empty title | Error: Title cannot be empty |
| Missing arguments | Error: Usage: update <id> <field> <value> |
| Invalid ID format | Error: Invalid task ID |

**Examples**:
```
> update 1 title "Buy groceries and snacks"
Task 1 updated.

> update 1 description "From the store on Main St"
Task 1 updated.

> update 999 title "Test"
Error: Task 999 not found
```

---

### `delete` - Remove Task

**Purpose**: Delete a task by ID

**Input**:
```
delete <id>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| id | Yes | Task ID (positive integer) |

**Output** (stdout):
```
Task <id> deleted.
```

**Errors** (stderr):
| Condition | Message |
|-----------|---------|
| Task not found | Error: Task <id> not found |
| Missing argument | Error: Usage: delete <id> |
| Invalid ID format | Error: Invalid task ID |

**Examples**:
```
> delete 2
Task 2 deleted.

> delete 999
Error: Task 999 not found
```

---

### `complete` - Mark Task Complete

**Purpose**: Mark a task as completed

**Input**:
```
complete <id>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| id | Yes | Task ID (positive integer) |

**Output** (stdout):
```
Task <id> marked as complete.
```

**Errors** (stderr):
| Condition | Message |
|-----------|---------|
| Task not found | Error: Task <id> not found |
| Missing argument | Error: Usage: complete <id> |
| Invalid ID format | Error: Invalid task ID |

**Examples**:
```
> complete 1
Task 1 marked as complete.
```

---

### `incomplete` - Mark Task Incomplete

**Purpose**: Mark a task as not completed

**Input**:
```
incomplete <id>
```

**Arguments**:
| Argument | Required | Description |
|----------|----------|-------------|
| id | Yes | Task ID (positive integer) |

**Output** (stdout):
```
Task <id> marked as incomplete.
```

**Errors** (stderr):
| Condition | Message |
|-----------|---------|
| Task not found | Error: Task <id> not found |
| Missing argument | Error: Usage: incomplete <id> |
| Invalid ID format | Error: Invalid task ID |

**Examples**:
```
> incomplete 1
Task 1 marked as incomplete.
```

---

### `help` - Show Help

**Purpose**: Display available commands and usage

**Input**:
```
help
```

**Arguments**: None

**Output** (stdout):
```
Todo CLI - Available Commands:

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
  complete 1
```

**Errors**: None

---

### `exit` - Quit Application

**Purpose**: Exit the application gracefully

**Input**:
```
exit
```

**Aliases**: `quit`, `q`, Ctrl+C, Ctrl+D

**Arguments**: None

**Output** (stdout):
```
Goodbye!
```

**Behavior**:
- Terminates the input loop
- Returns exit code 0
- All in-memory data is lost

---

## Unknown Command Handling

**Input**: Any unrecognized command

**Output** (stderr):
```
Error: Unknown command '<command>'. Type 'help' for available commands.
```

---

## Input Parsing Rules

1. Commands are case-insensitive (`ADD`, `add`, `Add` all work)
2. Leading/trailing whitespace is trimmed
3. Empty input (just Enter) is ignored
4. Arguments can be quoted for multi-word values: `"Buy groceries"`
5. Unquoted arguments are split by whitespace

---

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success (normal exit) |
| 1 | Error (invalid operation, not used in interactive mode) |
