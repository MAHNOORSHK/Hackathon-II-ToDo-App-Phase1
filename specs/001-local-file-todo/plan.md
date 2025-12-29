# Implementation Plan: Phase I - In-Memory Console Todo Application

**Branch**: `001-local-file-todo` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-local-file-todo/spec.md`

---

## Summary

Phase I implements a single-user, in-memory Python console application for managing todo tasks with five basic CRUD operations through a menu-based CLI. The application stores all data in memory using Python native data structures (lists/dictionaries), with sequential integer IDs for task identification. No external dependencies, no persistence, no files — just core Python standard library.

**Technical Approach**: Single Python program with three-layer separation: (1) Task data model and operations, (2) TaskManager for business logic, (3) CLI menu interface for user interaction. In-memory storage using a dictionary for O(1) task lookups by ID, with an auto-incrementing counter for ID generation.

---

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: Python standard library only (`sys` for exit, `builtins` for input/print)
**Storage**: In-memory Python dictionary (no files, no databases)
**Testing**: pytest for unit tests, built-in unittest as fallback
**Target Platform**: Cross-platform (Windows, macOS, Linux) - Python console application
**Project Type**: Single-file application (or minimal multi-file with clean separation)
**Performance Goals**: All operations complete within 1 second for up to 100 tasks
**Constraints**:
- No external dependencies (standard library only)
- No file I/O or persistence
- No network operations
- <100ms response time for menu operations
**Scale/Scope**:
- Single Python program (~300-500 lines of code)
- Support for up to 100 tasks in memory
- 5 core operations + menu system
- Unit test coverage >80%

---

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Article I: Spec-Driven Development ✅
- [x] Plan derives strictly from approved specification (`spec.md`)
- [x] No new features introduced beyond specification requirements
- [x] All design decisions trace back to functional requirements (FR-001 to FR-028)
- [x] Plan describes HOW to implement WHAT is specified

### Article II: Agent Behavior Rules ✅
- [x] No feature invention - only implements specified 5 operations
- [x] No deviation from specification constraints (in-memory, no persistence)
- [x] No advanced features beyond specification scope

### Article III: Phase Governance ✅
- [x] Strict Phase I scope maintained
- [x] No file persistence (even stricter than constitutional baseline)
- [x] No database (Phase II scope)
- [x] No web UI (Phase III scope)
- [x] No AI features (Phase IV scope)
- [x] No cloud infrastructure (Phase V scope)

### Article IV: Technology Constraints ✅
- [x] Python 3.11+ (as specified in constitution)
- [x] Standard library only (sys, builtins) - no external packages
- [x] No databases, files, or network operations
- [x] UV package manager not required (no dependencies to manage)

### Article V: Quality Principles ✅
- [x] Clean architecture: Task (data), TaskManager (logic), CLI (presentation)
- [x] Separation of concerns: data model, business logic, UI separate
- [x] >80% test coverage mandated
- [x] PEP 8 compliance required
- [x] Type hints required (mypy strict mode)

### Phase I Constraints (Article VIII, Section 8.1) ✅
- [x] Single-user application
- [x] No network communication
- [x] No database dependencies
- [x] No web UI (console only)
- [x] Pure Python implementation
- [x] In-memory storage (no file persistence - even more restrictive)

**GATE STATUS**: ✅ PASS - All constitutional requirements met, no violations

---

## Project Structure

### Documentation (this feature)

```text
specs/001-local-file-todo/
├── spec.md              # Feature specification
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0: Research and design decisions
├── data-model.md        # Phase 1: Task entity and data structures
├── quickstart.md        # Phase 1: Development setup and running instructions
├── contracts/           # Phase 1: Internal API contracts (if applicable)
└── tasks.md             # Phase 2: Task breakdown (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── todo_app.py          # Main application entry point
├── models/
│   └── task.py          # Task data model (entity)
├── services/
│   └── task_manager.py  # TaskManager business logic
└── cli/
    ├── menu.py          # Menu display and navigation
    └── handlers.py      # Operation handlers (add, view, update, delete, mark)

tests/
├── unit/
│   ├── test_task.py            # Task model unit tests
│   ├── test_task_manager.py    # TaskManager unit tests
│   └── test_handlers.py        # CLI handler unit tests
└── integration/
    └── test_app_integration.py # End-to-end workflow tests
```

**Structure Decision**: Single project structure (Option 1) with minimal separation into models, services, and CLI layers. This provides clean architecture while maintaining simplicity appropriate for a ~500-line application. The `src/` directory contains the application code, and `tests/` mirrors the structure for easy test discovery.

**Alternative Considered**: Single-file application (`todo_app.py`) was considered for maximum simplicity, but rejected because it would violate clean architecture principles and make testing more difficult. Multi-file structure enables proper separation of concerns and independent unit testing.

---

## Complexity Tracking

**No Violations** - This plan complies with all constitutional requirements and introduces no unnecessary complexity. The three-layer architecture (models, services, CLI) is the minimum necessary to achieve clean separation of concerns as mandated by Article V.

---

## High-Level Application Structure

### Application Entry Point

**File**: `src/todo_app.py`

**Responsibilities**:
- Initialize the TaskManager with empty in-memory storage
- Display welcome message warning about data loss
- Start the main menu loop
- Handle application exit with farewell message

**Flow**:
```python
def main():
    # 1. Initialize TaskManager (empty dictionary + ID counter)
    # 2. Display welcome message
    # 3. Enter menu loop (call run_menu_loop())
    # 4. On exit: Display farewell message
    # 5. Exit cleanly with sys.exit(0)
```

**Exit Handling**: When user selects option 6 (Exit), the application displays the farewell message confirming data loss and exits gracefully. No cleanup required since all data is in memory.

---

## In-Memory Data Structures

### Primary Storage: Task Dictionary

**Structure**:
```python
# Storage in TaskManager
tasks: dict[int, dict] = {}  # Key: task_id, Value: task data dict
next_id: int = 1              # Auto-incrementing ID counter
```

**Rationale**: Dictionary provides O(1) lookup by ID for all operations (get, update, delete, mark). Using task ID as key enables efficient validation of "task not found" scenarios.

**Task Data Structure**:
```python
task = {
    "id": 1,                    # int: unique, immutable
    "title": "Buy groceries",   # str: required, non-empty
    "status": "Incomplete"      # str: "Complete" or "Incomplete"
}
```

**Type Representation**: Use Python dictionaries for task data (simple, no external dependencies). Alternative class-based approach considered but dictionaries are simpler for this MVP scope.

### ID Generation Strategy

**Approach**: Sequential auto-incrementing integer starting from 1

**Implementation**:
```python
class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title: str) -> dict:
        task_id = self.next_id
        self.next_id += 1  # Increment for next task
        task = {"id": task_id, "title": title, "status": "Incomplete"}
        self.tasks[task_id] = task
        return task
```

**ID Reuse Prevention**: IDs are never reused. Even after deletion, the `next_id` counter continues incrementing (FR-010). Deleted task IDs remain "burned" for the session.

**Advantages**:
- Simple and predictable (users understand sequential IDs)
- No collisions (counter-based)
- No external dependencies (no UUID library needed)

---

## CLI Control Flow

### Main Menu Loop

**Flow**:
```
1. Display welcome message (once at startup)
2. Loop:
   a. Display main menu (6 options)
   b. Get user input (1-6)
   c. Validate input (numeric, range 1-6)
   d. If valid: Route to operation handler
   e. If invalid: Display error, re-display menu
   f. If exit (6): Break loop
3. Display farewell message
4. Exit application
```

**Implementation Location**: `src/cli/menu.py` - `run_menu_loop(task_manager: TaskManager)` function

**Menu Display**:
```
=== Welcome to Todo Console Application ===
All data is stored in memory and will be lost when you exit.

Main Menu:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Enter your choice (1-6): _
```

**Loop Control**: Use `while True` loop with explicit `break` on option 6. No sentinel values or complex state management.

### User Input Handling

**Input Validation Strategy**:

1. **Menu Selection Validation** (FR-020):
   ```python
   def get_menu_choice() -> int:
       try:
           choice = int(input("Enter your choice (1-6): "))
           if 1 <= choice <= 6:
               return choice
           else:
               print("✗ Error: Invalid option. Please select a valid menu option (1-6)")
               return 0  # Signal invalid
       except ValueError:
           print("✗ Error: Invalid input. Please enter a numeric value")
           return 0  # Signal invalid
   ```

2. **Task ID Validation** (FR-019):
   ```python
   def get_task_id(task_manager: TaskManager) -> int | None:
       try:
           task_id = int(input("Enter task ID: "))
           if task_manager.task_exists(task_id):
               return task_id
           else:
               print(f"✗ Error: Task with ID {task_id} not found")
               return None
       except ValueError:
           print("✗ Error: Invalid input. Please enter a numeric task ID")
           return None
   ```

3. **Task Title Validation** (FR-018):
   ```python
   def get_task_title() -> str:
       while True:
           title = input("Enter task title: ").strip()
           if title:
               return title
           else:
               print("✗ Error: Task title cannot be empty")
   ```

**Return to Menu**: After each operation (except Exit), prompt user to press Enter to return to menu (FR-016). This provides a pause for users to read success/error messages.

---

## Separation of Responsibilities

### Layer 1: Data Model (`src/models/task.py`)

**Responsibility**: Define Task entity structure and validation

**Functions**:
- `create_task(task_id: int, title: str) -> dict`: Create new task dictionary
- `validate_title(title: str) -> bool`: Validate title is non-empty after strip
- `is_complete(task: dict) -> bool`: Check if task status is "Complete"

**No Class Required**: Use module-level functions operating on dictionaries. Simpler than OOP for this small scope.

**Rationale**: Task "model" is just a dictionary structure with validation helpers. No need for Task class with methods since business logic lives in TaskManager.

### Layer 2: Business Logic (`src/services/task_manager.py`)

**Responsibility**: Manage task collection and enforce business rules

**Class**: `TaskManager`

**State**:
```python
class TaskManager:
    def __init__(self):
        self.tasks: dict[int, dict] = {}
        self.next_id: int = 1
```

**Operations** (map to FRs):
- `add_task(title: str) -> dict` - FR-001, FR-002, FR-012
- `get_all_tasks() -> list[dict]` - FR-004
- `get_task(task_id: int) -> dict | None` - FR-019
- `update_task(task_id: int, new_title: str) -> bool` - FR-005, FR-018
- `delete_task(task_id: int) -> bool` - FR-006
- `mark_complete(task_id: int) -> bool` - FR-007
- `mark_incomplete(task_id: int) -> bool` - FR-008
- `task_exists(task_id: int) -> bool` - Helper for FR-019
- `is_empty() -> bool` - Helper for FR-024

**Return Values**: Operations return task data (dict), boolean success, or None for errors. Callers (CLI handlers) use return values to display appropriate messages.

**No Exceptions for Not Found**: Return `None` or `False` instead of raising exceptions. CLI layer checks return values and displays error messages (FR-021, FR-023).

### Layer 3: Presentation (`src/cli/`)

**Responsibility**: Handle user interaction, display formatting, error messages

**Module**: `src/cli/menu.py`
- `run_menu_loop(task_manager: TaskManager) -> None`: Main menu loop
- `display_welcome() -> None`: Welcome message (FR-025)
- `display_menu() -> None`: Menu options (FR-013)
- `display_farewell() -> None`: Exit message (FR-027)
- `get_menu_choice() -> int`: Get and validate menu selection (FR-014, FR-020)

**Module**: `src/cli/handlers.py`
- `handle_add_task(task_manager: TaskManager) -> None`: Add task flow (FR-001, FR-022)
- `handle_view_tasks(task_manager: TaskManager) -> None`: Display task list (FR-004, FR-024)
- `handle_update_task(task_manager: TaskManager) -> None`: Update task flow (FR-005, FR-022, FR-023)
- `handle_delete_task(task_manager: TaskManager) -> None`: Delete task flow (FR-006, FR-022, FR-023)
- `handle_mark_task(task_manager: TaskManager) -> None`: Mark complete/incomplete flow (FR-007, FR-008, FR-022)

**Display Formatting**: Use simple string formatting for task list table (FR-004):
```python
def format_task_list(tasks: list[dict]) -> str:
    if not tasks:
        return "No tasks found. Your task list is empty."

    output = "--- Task List ---\n"
    output += "ID | Title                  | Status\n"
    output += "---|------------------------|------------\n"
    for task in tasks:
        output += f"{task['id']:<3}| {task['title']:<23}| {task['status']}\n"
    output += f"\nTotal: {len(tasks)} tasks"
    return output
```

**Dependency Direction**: CLI depends on TaskManager, TaskManager depends on Task model. No reverse dependencies (clean architecture).

---

## Error Handling Strategy

### Invalid Input Handling

**Principle**: Validate early, return to safe state, never crash

**Strategies by Error Type**:

1. **Non-Numeric Menu Input** (FR-021):
   - Catch `ValueError` from `int()` conversion
   - Display: "Invalid input. Please enter a numeric value"
   - Re-display menu, continue loop

2. **Out-of-Range Menu Input** (FR-021):
   - Check `1 <= choice <= 6`
   - Display: "Invalid option. Please select a valid menu option (1-6)"
   - Re-display menu, continue loop

3. **Empty Task Title** (FR-021):
   - Check `title.strip()`
   - Display: "Task title cannot be empty"
   - Re-prompt for title (loop in `get_task_title()`)

4. **Non-Numeric Task ID** (FR-021):
   - Catch `ValueError` from `int()` conversion
   - Display: "Invalid input. Please enter a numeric task ID"
   - Return None, handler returns to menu

5. **Non-Existent Task ID** (FR-021, FR-023):
   - Check `task_id in task_manager.tasks`
   - Display: "Task with ID X not found"
   - Return None, handler returns to menu

6. **Empty Task List Operations** (Edge case):
   - Check `task_manager.is_empty()` where appropriate
   - Display: "Task list is empty. No tasks to [operation]."
   - Return to menu

**No Exception Propagation**: Catch all validation errors in input functions or handlers. Never let exceptions propagate to main loop or cause crashes.

**Graceful Degradation**: All error paths return to main menu (FR-016). User can always recover by selecting a different operation or correcting input.

### Missing Task Handling

**Detection**: Before any operation requiring a task ID (update, delete, mark), validate task exists.

**Implementation**:
```python
def handle_update_task(task_manager: TaskManager) -> None:
    task_id = get_task_id(task_manager)  # Returns None if invalid/not found
    if task_id is None:
        return  # Error already displayed by get_task_id

    # Proceed with update...
```

**Consistency**: All handlers use same pattern — early return on validation failure after displaying error.

---

## Implementation Phases

### Phase 0: Research & Decisions (Covered in research.md)

- Python standard library capabilities for CLI (input/print sufficiency)
- Data structure choice (dict vs list vs class-based)
- Testing approach (pytest vs unittest)
- Code organization (single file vs multi-file)

### Phase 1: Core Components (Covered in data-model.md)

- Task entity definition
- TaskManager class design
- CLI structure and flow
- API contracts between layers

### Phase 2: Task Breakdown (Created by /sp.tasks)

- Detailed implementation tasks
- Test case specifications
- Acceptance criteria per task

---

## Testing Strategy

### Unit Testing Approach

**Coverage Target**: >80% (FR-015, NFR-015)

**Test Files**:
1. `tests/unit/test_task.py`:
   - Test `create_task()` with valid/invalid input
   - Test `validate_title()` edge cases (empty, whitespace, long)

2. `tests/unit/test_task_manager.py`:
   - Test `add_task()`: ID generation, status default, storage
   - Test `get_all_tasks()`: empty list, multiple tasks, ordering
   - Test `update_task()`: valid ID, invalid ID, empty title
   - Test `delete_task()`: valid ID, invalid ID, ID persistence
   - Test `mark_complete()`/`mark_incomplete()`: status changes, invalid ID
   - Test ID reuse prevention (delete + add, counter increments)

3. `tests/unit/test_handlers.py`:
   - Mock `input()` and `print()` for CLI testing
   - Test handler flows with mocked TaskManager
   - Test error message display for each error case

**Test Framework**: pytest (if available) or unittest (built-in fallback)

**Mocking Strategy**: Use `unittest.mock.patch` for input/print in CLI tests

### Integration Testing

**File**: `tests/integration/test_app_integration.py`

**Scenarios** (map to user stories):
1. Add task → View list (P1)
2. Add task → Update title → View list (P2)
3. Add task → Mark complete → View list (P2)
4. Add multiple tasks → Delete one → View list (P2)
5. Error recovery: Invalid input → Valid input → Success

**Approach**: Mock input sequence, capture print output, verify final state

---

## Performance Considerations

### Efficiency Guarantees

**O(1) Operations**:
- Add task: O(1) - dictionary insert
- Get task by ID: O(1) - dictionary lookup
- Update task: O(1) - dictionary lookup + update
- Delete task: O(1) - dictionary delete
- Mark complete/incomplete: O(1) - dictionary lookup + update

**O(n) Operations**:
- View all tasks: O(n) - iterate all tasks for display
- For n=100 tasks, this is <1ms on modern hardware

**No Performance Concerns**: All operations meet <1 second requirement for up to 100 tasks (NFR-001).

### Memory Efficiency

**Estimation**:
- Task dictionary: ~200 bytes per task
- 100 tasks: ~20KB total
- Python interpreter overhead: ~10-20MB
- Total: <25MB for entire application

**No Memory Management Needed**: Python garbage collector handles cleanup automatically.

---

## Development Setup

**Requirements**:
- Python 3.11+ installed
- No external dependencies (pip install not required)

**Running**:
```bash
python src/todo_app.py
```

**Testing**:
```bash
# If pytest available
pytest tests/ -v --cov=src --cov-report=term-missing

# Fallback: unittest
python -m unittest discover tests/ -v
```

**Linting**:
```bash
# If ruff available
ruff check src/ tests/

# If flake8 available
flake8 src/ tests/

# Fallback: no linting (manual PEP 8 review)
```

**Type Checking**:
```bash
# If mypy available
mypy src/ --strict

# Fallback: no type checking (manual review)
```

---

## Architectural Principles Applied

### Clean Architecture

**Layers**:
1. **Entities** (models/task.py): Pure data structures and validation
2. **Use Cases** (services/task_manager.py): Business logic, no I/O
3. **Interface Adapters** (cli/): User interaction, formatting, input/output

**Dependency Rule**: Arrows point inward — CLI depends on TaskManager, TaskManager depends on Task model. No reverse dependencies.

**Benefits**:
- Easy to test (mock TaskManager in CLI tests)
- Easy to migrate (swap in-memory storage for file/DB later)
- Easy to understand (clear separation of concerns)

### SOLID Principles

**Single Responsibility**:
- Task model: Data structure only
- TaskManager: Task collection management only
- CLI handlers: User interaction only

**Open/Closed**: TaskManager operations are closed for modification but open for extension (add new operations without changing existing ones)

**Dependency Inversion**: CLI depends on TaskManager abstraction (operations), not implementation details (dictionary storage)

---

## Risk Assessment

### Implementation Risks: LOW

**Simplicity Advantages**:
- No external dependencies → No integration failures
- No file I/O → No permission or corruption errors
- No network → No connectivity issues
- Standard library only → No version conflicts

**Potential Issues**:
1. **Input validation edge cases**: Mitigated by comprehensive unit tests
2. **Menu loop infinite loops**: Mitigated by explicit break conditions
3. **ID counter overflow**: Not a concern (32-bit int supports 2 billion tasks)

**Mitigation**: Comprehensive error handling, extensive testing, code review

---

## Migration Path to Phase II

**Design for Future**:
- TaskManager encapsulates storage → Easy to swap in-memory dict for file/database
- Task dictionary structure → Directly serializable to JSON for file storage
- Sequential IDs → Compatible with database auto-increment fields
- Clean architecture → Add persistence layer without changing business logic

**What Changes in Phase II**:
- Add file I/O in new `repositories/` layer
- Inject file repository into TaskManager
- Add save/load operations
- Keep CLI and business logic unchanged

**What Stays Same**:
- Task data structure
- TaskManager operations (add, update, delete, mark)
- CLI handlers and menu flow
- All tests (add file I/O tests)

---

## Acceptance Criteria Mapping

**This plan enables implementation of**:

- ✅ All 28 Functional Requirements (FR-001 to FR-028)
- ✅ All 5 User Stories (P1 and P2)
- ✅ All 10 Success Criteria (SC-001 to SC-010)
- ✅ All 19 Non-Functional Requirements (NFR-001 to NFR-019)
- ✅ All 8 Edge Cases
- ✅ All 5 Error Cases
- ✅ All 6 CLI Interaction Flows

**Traceability**: Every design decision in this plan maps back to specific requirements in the specification.

---

## Plan Status

**Status**: ✅ COMPLETE — Ready for Phase 0 (Research)

**Next Steps**:
1. Generate `research.md` (Phase 0: Resolve any unknowns, document design decisions)
2. Generate `data-model.md` (Phase 1: Detailed task entity and data structure definitions)
3. Generate `quickstart.md` (Phase 1: Developer setup instructions)
4. Generate `contracts/` (Phase 1: API contracts between layers)
5. Run `/sp.tasks` (Phase 2: Break down plan into implementation tasks)

**Constitutional Compliance**: ✅ VERIFIED — Plan complies with all articles of Evolution of Todo Constitution v1.0.0

**Specification Adherence**: ✅ VERIFIED — Plan implements all requirements from `spec.md` without adding new features

---

**Plan Completed By**: Claude Sonnet 4.5 (Implementation Planning Agent)
**Completion Date**: 2025-12-29
