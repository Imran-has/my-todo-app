# Data Model: Todo CLI Application (Phase I)

**Feature**: 001-todo-cli
**Date**: 2025-12-11
**Status**: Complete

## Entities

### Task

Represents a work item to be tracked by the user.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | int | Yes (auto) | Auto-generated | Unique identifier, sequential starting at 1 |
| `title` | str | Yes | - | Short description of the task (1+ characters) |
| `description` | str | No | "" | Detailed information about the task |
| `completed` | bool | No | False | Whether the task has been completed |

#### Validation Rules

| Field | Rule | Error Message |
|-------|------|---------------|
| `title` | Must not be empty or whitespace-only | "Title is required" |
| `title` | Must be a string | "Title must be text" |
| `description` | Must be a string if provided | "Description must be text" |
| `id` | Must be positive integer | "Invalid task ID" |

#### State Transitions

```
┌─────────────┐                    ┌─────────────┐
│  Incomplete │ ──── complete ───► │  Complete   │
│ (default)   │ ◄── incomplete ─── │             │
└─────────────┘                    └─────────────┘
```

- New tasks start as `completed = False`
- Tasks can be toggled between complete and incomplete
- Completion status does not affect other operations (update, delete)

## Storage

### TaskStorage (In-Memory)

A simple list-based storage for Task entities.

| Operation | Complexity | Description |
|-----------|------------|-------------|
| `add(task)` | O(1) | Append task to list |
| `get(id)` | O(n) | Linear search by ID |
| `get_all()` | O(1) | Return list reference |
| `update(id, fields)` | O(n) | Find and update task |
| `delete(id)` | O(n) | Find and remove task |

#### ID Generation

- Module-level counter starting at 1
- Increments for each new task
- IDs are never reused within a session
- Example: Tasks created in order get IDs 1, 2, 3...
- Deleting task 2 does not make ID 2 available again

## Relationships

```
┌─────────────────┐
│   TaskService   │
│                 │
│  - tasks: list  │
│  - next_id: int │
└────────┬────────┘
         │
         │ contains 0..n
         ▼
    ┌─────────┐
    │  Task   │
    │         │
    │  id     │
    │  title  │
    │  desc   │
    │  done   │
    └─────────┘
```

## Data Flow

### Create Task

```
User Input          Service              Storage
    │                  │                    │
    │  title, desc     │                    │
    ├─────────────────►│                    │
    │                  │  validate          │
    │                  │  generate id       │
    │                  │  create Task       │
    │                  ├───────────────────►│
    │                  │                    │ append to list
    │    Task          │                    │
    │◄─────────────────┤                    │
```

### Read Tasks

```
User Input          Service              Storage
    │                  │                    │
    │  "list"          │                    │
    ├─────────────────►│                    │
    │                  ├───────────────────►│
    │                  │                    │ return list
    │                  │◄───────────────────┤
    │   [Task, ...]    │                    │
    │◄─────────────────┤                    │
```

### Update Task

```
User Input          Service              Storage
    │                  │                    │
    │  id, new_title   │                    │
    ├─────────────────►│                    │
    │                  │  validate id       │
    │                  ├───────────────────►│
    │                  │                    │ find task
    │                  │◄───────────────────┤
    │                  │  validate fields   │
    │                  │  update task       │
    │    Task          │                    │
    │◄─────────────────┤                    │
```

### Delete Task

```
User Input          Service              Storage
    │                  │                    │
    │  id              │                    │
    ├─────────────────►│                    │
    │                  ├───────────────────►│
    │                  │                    │ find & remove
    │                  │◄───────────────────┤
    │   success        │                    │
    │◄─────────────────┤                    │
```

## Example Data

```python
# After adding three tasks and completing one:
tasks = [
    Task(id=1, title="Buy groceries", description="Milk, bread, eggs", completed=True),
    Task(id=2, title="Write report", description="Q4 summary", completed=False),
    Task(id=3, title="Call mom", description="", completed=False),
]
next_id = 4
```
