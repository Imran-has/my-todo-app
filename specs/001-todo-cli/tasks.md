# Tasks: Todo CLI Application (Phase I)

**Input**: Design documents from `/specs/001-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-commands.md, quickstart.md

**Tests**: TDD is MANDATORY per constitution. Tests MUST be written first and FAIL before implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow plan.md structure

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure per plan.md (src/, src/models/, src/services/, src/cli/, tests/, tests/unit/, tests/integration/)
- [x] T002 Create pyproject.toml with Python 3.13+ requirement, pytest, pytest-cov, ruff, mypy dependencies
- [x] T003 [P] Create src/__init__.py package marker
- [x] T004 [P] Create src/models/__init__.py package marker
- [x] T005 [P] Create src/services/__init__.py package marker
- [x] T006 [P] Create src/cli/__init__.py package marker
- [x] T007 [P] Create tests/__init__.py package marker
- [x] T008 [P] Create tests/unit/__init__.py package marker
- [x] T009 [P] Create tests/integration/__init__.py package marker
- [x] T010 Create tests/conftest.py with shared pytest fixtures (fresh TaskService instance)
- [x] T011 [P] Configure ruff.toml for PEP 8 linting
- [x] T012 [P] Configure pyproject.toml [tool.mypy] section for type checking

**Checkpoint**: Project structure ready, dependencies installed with `uv sync`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T013 Create custom exceptions in src/models/exceptions.py (TaskNotFoundError, ValidationError)
- [x] T014 Create Task dataclass in src/models/task.py with id (int), title (str), description (str), completed (bool) fields and type hints
- [x] T015 Export Task and exceptions from src/models/__init__.py
- [x] T016 Create TaskService class skeleton in src/services/task_service.py with tasks list and next_id counter
- [x] T017 Export TaskService from src/services/__init__.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks with title and optional description

**Independent Test**: Run add command, verify task appears in internal list with correct ID, title, description, and incomplete status

### Tests for User Story 1 (TDD - Write First, Must Fail)

- [x] T018 [P] [US1] Write unit test for add_task() with title and description in tests/unit/test_task_service.py
- [x] T019 [P] [US1] Write unit test for add_task() with title only (empty description) in tests/unit/test_task_service.py
- [x] T020 [P] [US1] Write unit test for add_task() with empty title raises ValidationError in tests/unit/test_task_service.py
- [x] T021 [P] [US1] Write unit test for add_task() returns Task with auto-generated sequential ID in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T022 [US1] Implement add_task(title, description="") method in src/services/task_service.py
- [x] T023 [US1] Add title validation (non-empty, non-whitespace) in add_task() method
- [x] T024 [US1] Implement ID generation (increment next_id counter) in add_task() method
- [x] T025 [US1] Verify all US1 unit tests pass

**Checkpoint**: User Story 1 service layer complete and tested

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can view all tasks with ID, title, description, and completion status

**Independent Test**: Add tasks, call list, verify all tasks returned with all fields

### Tests for User Story 2 (TDD - Write First, Must Fail)

- [x] T026 [P] [US2] Write unit test for get_all_tasks() returns empty list when no tasks in tests/unit/test_task_service.py
- [x] T027 [P] [US2] Write unit test for get_all_tasks() returns all tasks in tests/unit/test_task_service.py
- [x] T028 [P] [US2] Write unit test for get_task_by_id() returns correct task in tests/unit/test_task_service.py
- [x] T029 [P] [US2] Write unit test for get_task_by_id() raises TaskNotFoundError for invalid ID in tests/unit/test_task_service.py

### Implementation for User Story 2

- [x] T030 [US2] Implement get_all_tasks() method returning list copy in src/services/task_service.py
- [x] T031 [US2] Implement get_task_by_id(task_id) method with linear search in src/services/task_service.py
- [x] T032 [US2] Verify all US2 unit tests pass

**Checkpoint**: User Stories 1 AND 2 service layers complete - Core MVP functionality ready

---

## Phase 5: User Story 3 - Update a Task (Priority: P2)

**Goal**: Users can update task title or description by ID

**Independent Test**: Add task, update title, verify change persisted; update description, verify change persisted

### Tests for User Story 3 (TDD - Write First, Must Fail)

- [x] T033 [P] [US3] Write unit test for update_task() changes title in tests/unit/test_task_service.py
- [x] T034 [P] [US3] Write unit test for update_task() changes description in tests/unit/test_task_service.py
- [x] T035 [P] [US3] Write unit test for update_task() with invalid ID raises TaskNotFoundError in tests/unit/test_task_service.py
- [x] T036 [P] [US3] Write unit test for update_task() with empty title raises ValidationError in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T037 [US3] Implement update_task(task_id, title=None, description=None) method in src/services/task_service.py
- [x] T038 [US3] Add validation for empty title in update_task() method
- [x] T039 [US3] Verify all US3 unit tests pass

**Checkpoint**: User Story 3 complete - update functionality working

---

## Phase 6: User Story 4 - Delete a Task (Priority: P2)

**Goal**: Users can delete tasks by ID

**Independent Test**: Add task, delete by ID, verify task no longer in list

### Tests for User Story 4 (TDD - Write First, Must Fail)

- [x] T040 [P] [US4] Write unit test for delete_task() removes task from list in tests/unit/test_task_service.py
- [x] T041 [P] [US4] Write unit test for delete_task() with invalid ID raises TaskNotFoundError in tests/unit/test_task_service.py

### Implementation for User Story 4

- [x] T042 [US4] Implement delete_task(task_id) method in src/services/task_service.py
- [x] T043 [US4] Verify all US4 unit tests pass

**Checkpoint**: User Story 4 complete - delete functionality working

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status

**Independent Test**: Add task, mark complete, verify status; mark incomplete, verify status

### Tests for User Story 5 (TDD - Write First, Must Fail)

- [x] T044 [P] [US5] Write unit test for mark_complete() sets completed=True in tests/unit/test_task_service.py
- [x] T045 [P] [US5] Write unit test for mark_incomplete() sets completed=False in tests/unit/test_task_service.py
- [x] T046 [P] [US5] Write unit test for mark_complete() with invalid ID raises TaskNotFoundError in tests/unit/test_task_service.py
- [x] T047 [P] [US5] Write unit test for mark_incomplete() with invalid ID raises TaskNotFoundError in tests/unit/test_task_service.py

### Implementation for User Story 5

- [x] T048 [US5] Implement mark_complete(task_id) method in src/services/task_service.py
- [x] T049 [US5] Implement mark_incomplete(task_id) method in src/services/task_service.py
- [x] T050 [US5] Verify all US5 unit tests pass

**Checkpoint**: All service layer functionality complete and tested

---

## Phase 8: CLI Layer (All User Stories)

**Purpose**: Interactive command-line interface for all operations

### CLI Tests (Integration)

- [x] T051 [P] Write integration test for 'add' command output format in tests/integration/test_cli.py
- [x] T052 [P] Write integration test for 'list' command output format in tests/integration/test_cli.py
- [x] T053 [P] Write integration test for 'update' command output format in tests/integration/test_cli.py
- [x] T054 [P] Write integration test for 'delete' command output format in tests/integration/test_cli.py
- [x] T055 [P] Write integration test for 'complete' command output format in tests/integration/test_cli.py
- [x] T056 [P] Write integration test for 'incomplete' command output format in tests/integration/test_cli.py
- [x] T057 [P] Write integration test for 'help' command output in tests/integration/test_cli.py
- [x] T058 [P] Write integration test for unknown command error handling in tests/integration/test_cli.py

### CLI Implementation

- [x] T059 Implement command parser (split input, handle quotes) in src/cli/handlers.py
- [x] T060 Implement handle_add(args, service) function in src/cli/handlers.py
- [x] T061 Implement handle_list(service) function with formatted output in src/cli/handlers.py
- [x] T062 Implement handle_update(args, service) function in src/cli/handlers.py
- [x] T063 Implement handle_delete(args, service) function in src/cli/handlers.py
- [x] T064 Implement handle_complete(args, service) function in src/cli/handlers.py
- [x] T065 Implement handle_incomplete(args, service) function in src/cli/handlers.py
- [x] T066 Implement handle_help() function with usage text in src/cli/handlers.py
- [x] T067 Implement handle_unknown(command) function in src/cli/handlers.py
- [x] T068 Implement run_cli(service) main loop function in src/cli/handlers.py
- [x] T069 Export handlers from src/cli/__init__.py
- [x] T070 Verify all CLI integration tests pass

**Checkpoint**: CLI layer complete, all commands working

---

## Phase 9: Main Entry Point

**Purpose**: Application entry point and graceful exit handling

- [x] T071 Create src/main.py with main() function that initializes TaskService and runs CLI loop
- [x] T072 Add graceful exit handling (Ctrl+C, Ctrl+D) in src/main.py
- [x] T073 Add `if __name__ == "__main__"` block in src/main.py
- [x] T074 Test application runs with `python -m src.main`

**Checkpoint**: Application fully runnable from command line

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Code quality, documentation, and final validation

- [x] T075 [P] Run ruff linter and fix any PEP 8 violations
- [x] T076 [P] Run mypy type checker and fix any type errors
- [x] T077 [P] Add docstrings to all public functions and classes
- [x] T078 Run pytest with coverage: `pytest --cov=src --cov-report=term-missing`
- [x] T079 Verify coverage meets 80% minimum threshold (achieved: 87.69%)
- [x] T080 Run full application test per quickstart.md scenarios
- [x] T081 Create README.md with installation and usage instructions

**Checkpoint**: All quality gates passed, application production-ready

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup) ─────────────────────────────────────────────────────►
         │
         ▼
Phase 2 (Foundational) ──────────────────────────────────────────────►
         │
         ├──────────────┬──────────────┬──────────────┬──────────────┐
         ▼              ▼              ▼              ▼              ▼
     Phase 3        Phase 4        Phase 5        Phase 6        Phase 7
     (US1-Add)      (US2-List)     (US3-Update)   (US4-Delete)   (US5-Status)
         │              │              │              │              │
         └──────────────┴──────────────┴──────────────┴──────────────┘
                                       │
                                       ▼
                               Phase 8 (CLI Layer)
                                       │
                                       ▼
                               Phase 9 (Main Entry)
                                       │
                                       ▼
                               Phase 10 (Polish)
```

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Foundational phase only - No dependencies on other stories
- **User Story 2 (P1)**: Depends on Foundational phase only - No dependencies on other stories
- **User Story 3 (P2)**: Depends on Foundational phase only - Uses get_task_by_id from US2 implementation
- **User Story 4 (P2)**: Depends on Foundational phase only - Uses get_task_by_id from US2 implementation
- **User Story 5 (P2)**: Depends on Foundational phase only - Uses get_task_by_id from US2 implementation

### Within Each User Story

1. Tests MUST be written and FAIL before implementation (TDD)
2. Implement until tests pass
3. Story complete before moving to next priority (or parallel if staffed)

### Parallel Opportunities

**Phase 1 Parallel Tasks**: T003-T009, T011-T012 (all __init__.py and config files)

**User Story Test Tasks**: All test tasks within a story marked [P] can run in parallel

**CLI Tests**: T051-T058 can all run in parallel

---

## Parallel Example: User Story 1 Tests

```bash
# Launch all US1 tests together (TDD - write tests first):
Task T018: "Write unit test for add_task() with title and description"
Task T019: "Write unit test for add_task() with title only"
Task T020: "Write unit test for add_task() with empty title raises ValidationError"
Task T021: "Write unit test for add_task() returns Task with auto-generated ID"
```

---

## Implementation Strategy

### MVP First (User Stories 1 + 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Tasks)
5. **STOP and VALIDATE**: Core add/view workflow works
6. Can demo/validate MVP at this point

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 + 2 → Test independently → MVP ready!
3. Add User Story 3 → Test independently → Update works
4. Add User Story 4 → Test independently → Delete works
5. Add User Story 5 → Test independently → Status toggle works
6. Add CLI Layer → Full interactive application
7. Add Main Entry + Polish → Production ready

### Single Developer Execution Order

1. T001-T012 (Setup)
2. T013-T017 (Foundational)
3. T018-T025 (US1: Add Task - TDD)
4. T026-T032 (US2: View Tasks - TDD)
5. T033-T039 (US3: Update - TDD)
6. T040-T043 (US4: Delete - TDD)
7. T044-T050 (US5: Status - TDD)
8. T051-T070 (CLI Layer)
9. T071-T074 (Main Entry)
10. T075-T081 (Polish)

---

## Task Summary

| Phase | Tasks | Description |
|-------|-------|-------------|
| Setup | T001-T012 (12) | Project structure and configuration |
| Foundational | T013-T017 (5) | Core model and service skeleton |
| US1 (P1) | T018-T025 (8) | Add task functionality |
| US2 (P1) | T026-T032 (7) | View tasks functionality |
| US3 (P2) | T033-T039 (7) | Update task functionality |
| US4 (P2) | T040-T043 (4) | Delete task functionality |
| US5 (P2) | T044-T050 (7) | Status toggle functionality |
| CLI | T051-T070 (20) | Command-line interface |
| Main | T071-T074 (4) | Entry point |
| Polish | T075-T081 (7) | Quality and documentation |

**Total Tasks**: 81

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- TDD is MANDATORY: Write tests first, verify they FAIL, then implement
- Commit after each task or logical group
- Stop at any checkpoint to validate independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies
