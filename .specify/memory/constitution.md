<!--
  SYNC IMPACT REPORT
  ==================
  Version change: 0.0.0 → 1.0.0

  Modified principles: N/A (initial creation)

  Added sections:
    - Core Principles (6 principles: Clean Code, CLI Interface, In-Memory Storage,
      Separation of Concerns, Test-First, Simplicity)
    - Technology Stack section
    - Development Workflow section
    - Governance section

  Removed sections: N/A (initial creation)

  Templates requiring updates:
    ✅ plan-template.md - Compatible (Constitution Check section exists)
    ✅ spec-template.md - Compatible (requirements and user stories structure)
    ✅ tasks-template.md - Compatible (task categorization aligns with principles)

  Follow-up TODOs: None
-->

# Evolution of Todo Constitution

## Core Principles

### I. Clean Code

All Python code MUST be clean, readable, and maintainable.

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Keep functions small and focused (single responsibility)
- Use type hints for all function signatures
- Document public functions and classes with docstrings
- Avoid magic numbers and hardcoded strings; use constants

**Rationale**: Clean code reduces bugs, eases onboarding, and enables future phases
to build on a solid foundation.

### II. CLI Interface

The application MUST provide a command-line interface as the primary interaction method.

- Text-based input and output using stdin/stdout
- Errors MUST be written to stderr with meaningful messages
- Commands MUST be intuitive and follow Unix conventions
- Support both interactive mode and single-command execution
- Provide help text for all commands

**Rationale**: CLI interfaces are portable, scriptable, and provide a simple contract
for user interaction in Phase I.

### III. In-Memory Storage

All task data MUST be stored exclusively in-memory using Python lists.

- No external databases or file persistence in Phase I
- Data is ephemeral and lost when the application exits
- Task storage uses a single Python list as the source of truth
- No caching layers or external storage mechanisms

**Rationale**: In-memory storage simplifies Phase I implementation while allowing
future phases to introduce persistence layers without changing business logic.

### IV. Separation of Concerns

The codebase MUST follow clean architecture with clear separation of concerns.

- **Models**: Data structures representing domain entities (Task)
- **Services**: Business logic for task operations (CRUD)
- **CLI**: User interface handling input/output
- Each layer MUST be independently testable
- Dependencies flow inward: CLI → Services → Models

**Rationale**: Separation enables independent testing, easier maintenance, and smooth
evolution to distributed architecture in future phases.

### V. Test-First Development

Tests MUST be written before implementation code (TDD).

- Red-Green-Refactor cycle is mandatory
- Unit tests for all service functions
- Integration tests for CLI commands
- Minimum 80% code coverage target
- Tests MUST be deterministic and fast

**Rationale**: TDD ensures correctness from the start, provides regression protection,
and documents expected behavior.

### VI. Simplicity

Start simple; complexity MUST be justified.

- YAGNI (You Aren't Gonna Need It) applies strictly
- No premature optimization
- No abstractions for hypothetical future requirements
- Prefer readable code over clever code
- Three similar lines of code is better than a premature abstraction

**Rationale**: Phase I establishes a working foundation; complexity will be added
incrementally in subsequent phases when warranted.

## Technology Stack

The following technology constraints MUST be followed:

| Component | Requirement |
|-----------|-------------|
| Language | Python 3.13+ |
| Package Manager | UV |
| Testing Framework | pytest |
| Linting | ruff (or pylint) |
| Type Checking | mypy |
| Source Location | `/src` directory |

**Project Structure**:
```
src/
├── models/       # Data models (Task)
├── services/     # Business logic
├── cli/          # CLI handlers
└── main.py       # Entry point

tests/
├── unit/         # Unit tests
└── integration/  # CLI integration tests
```

## Development Workflow

All development MUST follow Spec-Driven Development (SDD) using Spec-Kit Plus:

1. **Specification**: Define features in `specs/<feature>/spec.md`
2. **Planning**: Create implementation plan in `specs/<feature>/plan.md`
3. **Task Generation**: Generate tasks in `specs/<feature>/tasks.md`
4. **Implementation**: Execute tasks following Red-Green-Refactor
5. **Documentation**: Update README.md and inline documentation

**Required Repository Contents**:
- `constitution.md` - This file
- `specs/` - All generated specifications
- `src/` - Python source code
- `tests/` - Test suite
- `README.md` - Project documentation
- `CLAUDE.md` - Claude Code configuration

**Commit Standards**:
- Atomic commits (one logical change per commit)
- Descriptive commit messages
- Tests MUST pass before commit

## Governance

This constitution is the authoritative source for all development decisions.

**Amendment Process**:
1. Propose change with rationale
2. Document impact on existing code
3. Update version according to semantic versioning
4. Record change in Prompt History

**Compliance**:
- All PRs MUST verify compliance with these principles
- Violations require explicit justification in PR description
- Complexity additions MUST be documented in plan.md

**Version Policy**:
- MAJOR: Breaking changes to governance or principles
- MINOR: New principles or significant guidance expansion
- PATCH: Clarifications, wording, non-semantic refinements

**Version**: 1.0.0 | **Ratified**: 2025-12-11 | **Last Amended**: 2025-12-11
