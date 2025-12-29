# Research & Design Decisions: Phase I - In-Memory Console Todo Application

**Feature**: 001-local-file-todo
**Date**: 2025-12-29
**Phase**: Phase 0 - Research & Decisions

---

## Overview

This document captures all research findings and design decisions made during the planning phase for Phase I implementation. All decisions are made in service of the specification requirements while maintaining constitutional compliance and clean architecture principles.

---

## Research Areas

### 1. Python Standard Library Capabilities for CLI

**Question**: Can we build a fully-functional menu-based CLI using only Python standard library (no external dependencies like `click` or `rich`)?

**Research Findings**:
- `builtins.input()`: Sufficient for reading user input with prompts
- `builtins.print()`: Sufficient for output display with formatting
- String formatting (`f-strings`, `.format()`, `%`): Adequate for table layouts
- `sys.exit()`: Clean application termination
- No terminal control codes needed (no colored output required per specification)

**Decision**: **Use Python standard library only**

**Rationale**:
- Specification explicitly states no external dependencies (NFR-017, constitutional requirement)
- `input()` and `print()` provide all necessary I/O capabilities
- Simple string formatting handles table display for task list (FR-004)
- No colored output or fancy formatting required by specification

**Alternatives Considered**:
- **click**: Rich CLI framework with command routing, validation, help generation
  - **Rejected**: Adds external dependency, overkill for simple menu system
- **rich**: Beautiful terminal formatting, tables, colors
  - **Rejected**: Specification explicitly excludes colored output/ASCII art
- **argparse**: Command-line argument parsing
  - **Rejected**: Not applicable (menu-driven app, not command-line args)

**Implications**:
- Manual input validation required (no framework helpers)
- Manual menu display and routing
- Simplified testing (no framework mocking required)

---

### 2. Data Structure Choice for Task Storage

**Question**: What Python data structure should store tasks in memory for optimal performance and simplicity?

**Options Evaluated**:

#### Option A: List of Dictionaries
```python
tasks = [
    {"id": 1, "title": "Task 1", "status": "Incomplete"},
    {"id": 2, "title": "Task 2", "status": "Complete"}
]
```
**Pros**:
- Simple, intuitive structure
- Easy to iterate for display (`for task in tasks`)
- Direct JSON serialization (useful for Phase II)

**Cons**:
- O(n) lookup by ID (must iterate to find task)
- O(n) deletion by ID (must find then remove)
- Inefficient for update/delete/mark operations

#### Option B: Dictionary with ID Keys
```python
tasks = {
    1: {"id": 1, "title": "Task 1", "status": "Incomplete"},
    2: {"id": 2, "title": "Task 2", "status": "Complete"}
}
```
**Pros**:
- **O(1) lookup by ID** (optimal performance)
- **O(1) update by ID** (efficient)
- **O(1) deletion by ID** (efficient)
- Easy validation of task existence (`id in tasks`)

**Cons**:
- Slightly less intuitive than list
- Must convert to list for display iteration

#### Option C: Class-based with Internal List
```python
class Task:
    def __init__(self, id, title):
        self.id = id
        self.title = title
        self.status = "Incomplete"

tasks = [Task(1, "Task 1"), Task(2, "Task 2")]
```
**Pros**:
- Object-oriented, methods encapsulate behavior
- Type safety with attributes

**Cons**:
- More complex (unnecessary for simple data structure)
- Requires custom serialization for Phase II
- Violates YAGNI (You Aren't Gonna Need It)

**Decision**: **Dictionary with ID keys (Option B)**

**Rationale**:
- **Performance**: O(1) operations for get/update/delete/mark (meets NFR-001)
- **Simplicity**: Built-in Python dict, no custom classes needed
- **Validation**: Easy to check task existence (`task_id in self.tasks`)
- **Migration Ready**: Can easily serialize dict to JSON in Phase II

**Trade-off Accepted**: Must convert to list for display iteration, but this is O(n) only for view operations (acceptable per NFR-001).

---

### 3. ID Generation Strategy

**Question**: How should we generate unique task IDs that meet the requirements (unique, immutable, not reused)?

**Options Evaluated**:

#### Option A: Sequential Integer Counter
```python
next_id = 1
# On add:
task_id = next_id
next_id += 1
```
**Pros**:
- Simple, predictable, human-readable (1, 2, 3, ...)
- No external libraries
- Guaranteed uniqueness (counter never decrements)
- User-friendly (easy to remember and type)

**Cons**:
- IDs reveal order of creation
- Predictable sequence

#### Option B: UUID (Universally Unique Identifier)
```python
import uuid
task_id = str(uuid.uuid4())  # "550e8400-e29b-41d4-a716-446655440000"
```
**Pros**:
- Globally unique (no collisions across sessions/systems)
- Unpredictable

**Cons**:
- **Requires `uuid` module** (still standard library, but unnecessary)
- Long, hard to remember/type for users
- String type (less efficient than int for dict keys)
- Overkill for single-session, single-user app

#### Option C: Timestamp-based
```python
import time
task_id = int(time.time() * 1000)  # Millisecond timestamp
```
**Pros**:
- Unique within millisecond precision
- Sortable by creation time

**Cons**:
- Requires `time` module
- Not human-friendly (large numbers)
- Collision risk if tasks created in same millisecond

**Decision**: **Sequential Integer Counter (Option A)**

**Rationale**:
- **Specification Requirement**: FR-002 specifies "numeric identifier" starting from 1 and incrementing
- **User-Friendly**: Users can easily reference task 1, 2, 3 in CLI
- **Simplicity**: No external modules, just a counter variable
- **Constitutional**: Aligns with "simplicity" principle (Article V, Section 5.3)

**ID Reuse Prevention**: Counter never decrements, even after deletion. Deleted IDs are "burned" for the session (FR-010).

---

### 4. Testing Approach and Framework

**Question**: What testing framework should we use, and what level of mocking is appropriate?

**Options Evaluated**:

#### Option A: pytest
**Pros**:
- Modern, popular Python testing framework
- Simple assertion syntax (`assert x == y`)
- Rich plugin ecosystem (coverage, mocking)
- Better test discovery and reporting

**Cons**:
- External dependency (requires `pip install pytest`)
- Violates "standard library only" constraint

#### Option B: unittest (Standard Library)
**Pros**:
- **Built-in** (no external dependencies)
- Full-featured (assertions, mocking, test discovery)
- Sufficient for unit and integration testing

**Cons**:
- More verbose syntax (`self.assertEqual(x, y)`)
- Older API design

**Decision**: **unittest (Option B) with pytest as optional enhancement**

**Rationale**:
- **Constitutional Compliance**: Standard library only (NFR-017)
- **Sufficient Capabilities**: unittest provides all necessary testing features
- **Practical Flexibility**: Developers with pytest can use it, but not required

**Testing Strategy**:
- **Unit Tests**: Mock `input()`/`print()` using `unittest.mock.patch`
- **Integration Tests**: Mock full input sequences, verify output and state
- **Coverage Target**: >80% per NFR-015

**Mocking Approach**:
```python
from unittest.mock import patch

def test_add_task_success():
    task_manager = TaskManager()
    with patch('builtins.input', return_value='Buy groceries'):
        with patch('builtins.print') as mock_print:
            handle_add_task(task_manager)
            mock_print.assert_called_with("✓ Task added successfully: [1] Buy groceries")
```

---

### 5. Code Organization: Single File vs Multi-File

**Question**: Should we implement as a single `todo_app.py` file or separate into modules?

**Options Evaluated**:

#### Option A: Single File
```
src/
└── todo_app.py  (~500 lines)
```
**Pros**:
- Maximum simplicity (one file to run)
- No import management
- Easy distribution

**Cons**:
- **Violates clean architecture** (no layer separation)
- Hard to test (must import entire app)
- Poor separation of concerns

#### Option B: Multi-File with Layer Separation
```
src/
├── todo_app.py           # Entry point (~50 lines)
├── models/
│   └── task.py           # Task model (~50 lines)
├── services/
│   └── task_manager.py   # Business logic (~100 lines)
└── cli/
    ├── menu.py           # Menu loop (~100 lines)
    └── handlers.py       # Operation handlers (~200 lines)
```
**Pros**:
- **Clean architecture** (clear layer boundaries)
- **Testable** (import TaskManager independently of CLI)
- **Maintainable** (easy to find and modify code)
- **Scalable** (easy to add features in Phase II)

**Cons**:
- Slightly more complex (multiple files)
- Requires import management

**Decision**: **Multi-File with Layer Separation (Option B)**

**Rationale**:
- **Constitutional Requirement**: Article V, Section 5.1 mandates clean architecture with layer separation
- **Testability**: Cannot effectively unit test TaskManager if mixed with CLI code
- **Separation of Concerns**: NFR-012 requires clear separation between data model, business logic, and presentation
- **Migration Ready**: Phase II persistence layer can be added without touching existing code

**Trade-off**: Slight increase in complexity justified by constitutional mandate and long-term maintainability.

---

### 6. Task Status Representation

**Question**: Should task status be a boolean (`complete: bool`) or string (`status: "Complete"/"Incomplete"`)?

**Options Evaluated**:

#### Option A: Boolean
```python
task = {"id": 1, "title": "Task", "complete": True}
```
**Pros**:
- Memory efficient (1 byte)
- Fast comparison (`if task['complete']`)

**Cons**:
- Not self-documenting in display
- Requires mapping for user display ("Complete" vs "Incomplete")

#### Option B: String Enum
```python
task = {"id": 1, "title": "Task", "status": "Complete"}  # or "Incomplete"
```
**Pros**:
- **Self-documenting** (clear in code and display)
- No mapping needed for user output
- Extensible (could add "In Progress" in future phases)

**Cons**:
- Slightly more memory (string vs boolean)
- String comparison (negligible performance difference)

**Decision**: **String Status (Option B)**

**Rationale**:
- **Specification Alignment**: FR-009 specifies `status` (string: "Complete"/"Incomplete")
- **User Display**: Directly displayable without transformation (FR-004, FR-022)
- **Code Clarity**: `task['status'] == "Complete"` is more readable than `task['complete'] == True`

**Implementation**:
```python
STATUS_COMPLETE = "Complete"
STATUS_INCOMPLETE = "Incomplete"

def mark_complete(task_id: int) -> bool:
    task = self.tasks.get(task_id)
    if task:
        task['status'] = STATUS_COMPLETE
        return True
    return False
```

---

### 7. Error Handling Philosophy

**Question**: Should we raise exceptions for errors or return None/False?

**Options Evaluated**:

#### Option A: Exception-Based
```python
def get_task(task_id: int) -> dict:
    if task_id not in self.tasks:
        raise TaskNotFoundError(f"Task {task_id} not found")
    return self.tasks[task_id]
```
**Pros**:
- Pythonic (exceptions are normal in Python)
- Forces caller to handle errors

**Cons**:
- Requires try/except blocks throughout CLI
- More verbose error handling
- Can propagate unexpectedly

#### Option B: Return None/False
```python
def get_task(task_id: int) -> dict | None:
    return self.tasks.get(task_id)  # Returns None if not found

def delete_task(task_id: int) -> bool:
    if task_id in self.tasks:
        del self.tasks[task_id]
        return True
    return False
```
**Pros**:
- **Simpler error handling** (if/else instead of try/except)
- Explicit in type hints (`-> dict | None`, `-> bool`)
- Easy to check at call site

**Cons**:
- Less Pythonic (exceptions are "easier to ask forgiveness")
- Caller must remember to check return value

**Decision**: **Return None/False (Option B)**

**Rationale**:
- **Simplicity**: Cleaner CLI handler code without try/except blocks
- **Explicit**: Type hints make error cases obvious
- **User-Friendly**: CLI can check return value and display specific error message (FR-021, FR-023)
- **Constitutional**: Aligns with simplicity principle (Article V, Section 5.7)

**Example**:
```python
def handle_delete_task(task_manager):
    task_id = get_task_id(task_manager)
    if task_id is None:  # Validation failed
        return  # Error already displayed

    if task_manager.delete_task(task_id):
        print("✓ Task deleted successfully")
    else:
        print(f"✗ Error: Task with ID {task_id} not found")
```

---

### 8. Input Validation: Immediate vs Deferred

**Question**: Should we validate input immediately in input functions or defer to business logic?

**Options Evaluated**:

#### Option A: Immediate Validation in Input Functions
```python
def get_task_title() -> str:
    while True:
        title = input("Enter task title: ").strip()
        if title:
            return title
        else:
            print("✗ Error: Task title cannot be empty")
```
**Pros**:
- **User-friendly** (immediate feedback, re-prompt on error)
- Guarantees valid input to business logic
- Centralized validation in input layer

**Cons**:
- Input function has validation logic

#### Option B: Deferred Validation in Business Logic
```python
def get_task_title() -> str:
    return input("Enter task title: ").strip()

# In TaskManager:
def add_task(title: str) -> dict | None:
    if not title:
        return None  # Invalid title
    # ...
```
**Pros**:
- Separation of input and validation
- Business logic enforces rules

**Cons**:
- **Poor UX** (user returns to menu instead of re-prompt)
- Duplicated validation (input layer and business layer)

**Decision**: **Immediate Validation in Input Functions (Option A)**

**Rationale**:
- **User Experience**: FR-018, FR-021 specify re-prompting on empty title (not return to menu)
- **Error Handling Strategy**: Specification requires "prompts again without crashing" (User Story 1, Scenario 3)
- **Practical**: Input layer knows how to re-prompt; business logic doesn't

**Trade-off**: Input functions have validation logic, but improves UX significantly.

---

## Summary of Key Decisions

| Decision Area | Choice | Primary Rationale |
|---------------|--------|-------------------|
| CLI Library | Python standard library only | Constitutional requirement (NFR-017) |
| Task Storage | Dictionary with ID keys | O(1) operations, performance (NFR-001) |
| ID Generation | Sequential integer counter | Specification requirement (FR-002) |
| Testing Framework | unittest (pytest optional) | Standard library only (NFR-017) |
| Code Organization | Multi-file with layers | Clean architecture mandate (Article V) |
| Task Status | String ("Complete"/"Incomplete") | Specification alignment (FR-009) |
| Error Handling | Return None/False | Simplicity, explicit type hints |
| Input Validation | Immediate in input functions | User experience (FR-018, FR-021) |

---

## Design Patterns Applied

### 1. **Repository Pattern** (Lightweight)
- TaskManager acts as in-memory repository
- Encapsulates storage details (dictionary implementation)
- Easy to swap storage in Phase II (add file/database repository)

### 2. **Handler Pattern** (CLI)
- Each menu option has dedicated handler function
- Clean separation of operation logic
- Easy to test independently

### 3. **Validation Pattern** (Input Layer)
- Input functions validate and sanitize
- Return only valid data to business logic
- Re-prompt on errors (user-friendly)

---

## Performance Analysis

### Operation Complexity

| Operation | Complexity | Worst-Case (100 tasks) | Meets NFR-001 (<1s)? |
|-----------|------------|------------------------|----------------------|
| Add Task | O(1) | <1ms | ✅ Yes |
| Get Task by ID | O(1) | <1ms | ✅ Yes |
| Update Task | O(1) | <1ms | ✅ Yes |
| Delete Task | O(1) | <1ms | ✅ Yes |
| Mark Complete/Incomplete | O(1) | <1ms | ✅ Yes |
| View All Tasks | O(n) | ~10ms (100 tasks) | ✅ Yes |

**Conclusion**: All operations comfortably meet performance requirements.

---

## Memory Estimation

**Per Task**:
- Dictionary overhead: ~240 bytes
- ID (int): ~28 bytes
- Title (str, avg 30 chars): ~80 bytes
- Status (str, 10 chars): ~60 bytes
- **Total per task**: ~400 bytes

**For 100 Tasks**: ~40 KB
**Python Interpreter**: ~10-20 MB
**Total Application**: <25 MB

**Conclusion**: Memory usage well within acceptable limits.

---

## Migration Considerations for Phase II

### What Stays the Same:
- Task dictionary structure (directly serializable to JSON)
- TaskManager operation signatures
- CLI handlers and menu flow
- Sequential ID strategy (compatible with DB auto-increment)

### What Changes:
- Add `repository/` layer with file I/O
- Inject repository into TaskManager constructor
- Add `save()` and `load()` methods
- Add file path configuration

### Clean Migration Path:
```python
# Phase I (in-memory):
task_manager = TaskManager()

# Phase II (file-based):
repository = JsonFileRepository("todos.json")
task_manager = TaskManager(repository=repository)
```

**Key Insight**: Clean architecture enables Phase II persistence with minimal changes to existing code.

---

## Risks and Mitigations

### Risk 1: Input Validation Edge Cases
**Risk**: User inputs unexpected characters or extremely long strings
**Mitigation**: Comprehensive unit tests for all validation functions; explicit whitespace trimming

### Risk 2: Menu Loop Infinite Loops
**Risk**: Bugs in loop control could trap user in infinite loop
**Mitigation**: Explicit `break` condition on option 6; integration tests verify exit flow

### Risk 3: ID Counter Overflow
**Risk**: Counter exceeds max integer size
**Mitigation**: Python 3 has arbitrary precision integers; overflow impossible in practice

**Overall Risk Level**: 🟢 LOW — Simple scope, standard library, no I/O, no external dependencies

---

## Constitutional Compliance Verification

- ✅ **Article I**: Plan derives from spec, no feature invention
- ✅ **Article II**: No deviations from specification
- ✅ **Article III**: Strict Phase I scope, no future-phase features
- ✅ **Article IV**: Python 3.11+, standard library only
- ✅ **Article V**: Clean architecture, >80% coverage, separation of concerns

**Status**: ✅ All research decisions comply with Evolution of Todo Constitution v1.0.0

---

## Research Phase Complete

**Status**: ✅ COMPLETE — All unknowns resolved, ready for Phase 1 (Design)

**Next Step**: Generate `data-model.md` with detailed task entity and data structure definitions

**Date Completed**: 2025-12-29
