# Research: Todo CLI Application (Phase I)

**Feature**: 001-todo-cli
**Date**: 2025-12-11
**Status**: Complete

## Overview

This document captures technology decisions and research for the Phase I Todo CLI application. The constitution pre-defines most technology choices, so research focuses on implementation patterns and best practices.

## Technology Decisions

### 1. Data Model Implementation

**Decision**: Use Python `dataclass` for the Task entity

**Rationale**:
- Built into Python 3.7+ (no external dependencies)
- Provides automatic `__init__`, `__repr__`, `__eq__`
- Supports type hints natively
- Immutable option available with `frozen=True` if needed
- Cleaner than manual class definition

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| Plain dict | No type safety, no structure enforcement |
| NamedTuple | Immutable by default, less flexible for updates |
| Pydantic | External dependency (violates simplicity) |
| attrs | External dependency |

### 2. CLI Implementation Pattern

**Decision**: Simple input loop with command parsing (no framework)

**Rationale**:
- Constitution mandates simplicity and no unnecessary dependencies
- Interactive loop is straightforward for Phase I scope
- Commands are simple: add, list, update, delete, complete, incomplete, help, exit
- No complex argument parsing needed

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| Click | External dependency |
| argparse | Over-engineered for interactive mode |
| Typer | External dependency |
| cmd module | More complex than needed |

### 3. ID Generation Strategy

**Decision**: Sequential integer counter starting at 1

**Rationale**:
- Simple and predictable for users
- Easy to implement with a module-level counter
- Matches spec assumption: "Task IDs are sequential integers starting from 1"
- No need for UUID complexity in Phase I

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| UUID | Overkill for in-memory, single-session app |
| Timestamp-based | Unnecessarily complex |
| Random | User-unfriendly for CLI operations |

### 4. Storage Implementation

**Decision**: Python list with linear search

**Rationale**:
- Constitution mandates "Python lists only"
- Linear search O(n) is acceptable for expected scale
- Simple to implement and understand
- No premature optimization (YAGNI)

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| dict by ID | Constitution specifies list |
| SQLite in-memory | External complexity |
| Sorted list + binary search | Premature optimization |

### 5. Error Handling Pattern

**Decision**: Custom exception classes with user-friendly messages

**Rationale**:
- Clean separation between service errors and CLI display
- Allows services to raise specific exceptions
- CLI catches and formats for stderr output
- Follows constitution: "Errors MUST be written to stderr"

**Implementation**:
```python
class TaskNotFoundError(Exception):
    """Raised when task ID doesn't exist."""
    pass

class ValidationError(Exception):
    """Raised when input validation fails."""
    pass
```

### 6. Testing Strategy

**Decision**: pytest with fixtures, separate unit and integration tests

**Rationale**:
- Constitution mandates pytest
- Unit tests for TaskService (isolated, fast)
- Integration tests for CLI (end-to-end command testing)
- Fixtures provide fresh task storage for each test

**Coverage Target**: 80% minimum (per constitution)

## Best Practices Applied

### Python CLI Best Practices

1. **Output conventions**:
   - Normal output → stdout
   - Errors → stderr
   - Exit code 0 for success, non-zero for errors

2. **Input handling**:
   - Strip whitespace from user input
   - Validate before processing
   - Provide clear prompts

3. **Help text**:
   - Show all available commands
   - Brief description for each
   - Example usage where helpful

### Clean Architecture Best Practices

1. **Layer dependencies**:
   - CLI depends on Services
   - Services depend on Models
   - Models have no dependencies

2. **Single responsibility**:
   - Models: Data structure only
   - Services: Business logic only
   - CLI: User interaction only

3. **Testability**:
   - Services testable without CLI
   - Inject storage dependency for testing

## Unknowns Resolved

| Unknown | Resolution |
|---------|------------|
| None | All technology decisions defined by constitution |

## Next Steps

Proceed to Phase 1: Design & Contracts
- Create data-model.md with Task entity specification
- Create contracts/ with CLI command specifications
- Create quickstart.md with usage guide
