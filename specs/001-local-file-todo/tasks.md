# Tasks: Phase I - In-Memory Console Todo Application

**Input**: Design documents from `/specs/001-local-file-todo/`
**Prerequisites**: plan.md, spec.md, data-model.md, research.md, quickstart.md

**Tests**: Unit tests are included (>80% coverage requirement per NFR-015)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

---

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1-US5)
- Include exact file paths in descriptions

---

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All paths are relative to repository root: `D:\Mahnoor\Q4 Agentic AI\hackathon-II-ToDo-Lists`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure: `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`, `tests/unit/`, `tests/integration/`
- [ ] T002 [P] Create empty `__init__.py` files in all Python packages: `src/__init__.py`, `src/models/__init__.py`, `src/services/__init__.py`, `src/cli/__init__.py`, `tests/__init__.py`
- [ ] T003 [P] Create placeholder files: `src/todo_app.py`, `src/models/task.py`, `src/services/task_manager.py`, `src/cli/menu.py`, `src/cli/handlers.py`

**Checkpoint**: Project structure ready

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model and utilities that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Task Data Model (Spec: FR-009, FR-010, FR-011, FR-012 | Plan: Section "Layer 1: Data Model")

- [ ] T004 [P] Define task constants in `src/models/task.py`: `STATUS_COMPLETE = "Complete"`, `STATUS_INCOMPLETE = "Incomplete"`, `MAX_TITLE_LENGTH = 200`
- [ ] T005 [P] Implement `validate_title(title: str) -> bool` function in `src/models/task.py` (checks non-empty after strip, max 200 chars)
- [ ] T006 [P] Implement `create_task(task_id: int, title: str) -> dict` function in `src/models/task.py` (returns task dict with id, title, status="Incomplete")
- [ ] T007 [P] Implement `is_valid_status(status: str) -> bool` function in `src/models/task.py` (checks status is "Complete" or "Incomplete")

### TaskManager Core (Spec: FR-002, FR-003 | Plan: Section "Layer 2: Business Logic")

- [ ] T008 Implement `TaskManager.__init__()` in `src/services/task_manager.py`: Initialize `self.tasks = {}` and `self.next_id = 1`
- [ ] T009 [P] Implement `TaskManager.task_exists(task_id: int) -> bool` in `src/services/task_manager.py`: Check if task_id in self.tasks
- [ ] T010 [P] Implement `TaskManager.is_empty() -> bool` in `src/services/task_manager.py`: Return len(self.tasks) == 0

### Unit Tests for Foundation

- [ ] T011 [P] Write unit tests for `validate_title()` in `tests/unit/test_task.py`: Test empty string, whitespace, valid title, 200 char boundary, >200 chars
- [ ] T012 [P] Write unit tests for `create_task()` in `tests/unit/test_task.py`: Test task structure, default status, ID assignment
- [ ] T013 [P] Write unit tests for `TaskManager.__init__()` in `tests/unit/test_task_manager.py`: Test initial state (empty dict, next_id=1)
- [ ] T014 [P] Write unit tests for `task_exists()` and `is_empty()` in `tests/unit/test_task_manager.py`: Test empty manager, after adding tasks

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks with a title, and receive confirmation with auto-generated ID

**Independent Test**: Launch app → Select "Add Task" → Enter title → See confirmation "✓ Task added successfully: [ID] [Title]"

**Spec Reference**: User Story 1 (lines 26-41), FR-001, FR-002, FR-018, FR-022
**Plan Reference**: Section "Add Task (Create)", "ID Generation Strategy"

### Implementation for User Story 1

- [ ] T015 [US1] Implement `TaskManager.add_task(title: str) -> dict` in `src/services/task_manager.py`: Validate title, assign ID from next_id, increment next_id, create task, store in self.tasks, return task dict
- [ ] T016 [US1] Implement `get_task_title() -> str` in `src/cli/handlers.py`: Loop until non-empty title provided, strip whitespace, display error "Task title cannot be empty" if empty
- [ ] T017 [US1] Implement `handle_add_task(task_manager: TaskManager) -> None` in `src/cli/handlers.py`: Call get_task_title(), call task_manager.add_task(), display success message "✓ Task added successfully: [ID] [Title]"

### Unit Tests for User Story 1

- [ ] T018 [P] [US1] Write unit tests for `add_task()` in `tests/unit/test_task_manager.py`: Test ID generation (1, 2, 3...), status default, title validation, task storage, return value
- [ ] T019 [P] [US1] Write unit tests for `handle_add_task()` in `tests/unit/test_handlers.py`: Mock input/print, test successful add, test empty title re-prompt

**Checkpoint**: At this point, users can add tasks and see confirmation (core value delivered)

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can view all tasks in a formatted list showing ID, title, and status

**Independent Test**: Add 3 tasks → Select "View Task List" → See formatted table with all 3 tasks

**Spec Reference**: User Story 2 (lines 44-59), FR-004, FR-024
**Plan Reference**: Section "Get All Tasks (Read)", "Display Formatting"

### Implementation for User Story 2

- [ ] T020 [US2] Implement `TaskManager.get_all_tasks() -> list[dict]` in `src/services/task_manager.py`: Convert self.tasks.values() to list, sort by ID, return list
- [ ] T021 [US2] Implement `format_task_list(tasks: list[dict]) -> str` in `src/cli/handlers.py`: Format as table with columns "ID | Title | Status", handle empty list with "No tasks found. Your task list is empty.", include total count
- [ ] T022 [US2] Implement `handle_view_tasks(task_manager: TaskManager) -> None` in `src/cli/handlers.py`: Call get_all_tasks(), call format_task_list(), print formatted output

### Unit Tests for User Story 2

- [ ] T023 [P] [US2] Write unit tests for `get_all_tasks()` in `tests/unit/test_task_manager.py`: Test empty list, single task, multiple tasks, sorted by ID
- [ ] T024 [P] [US2] Write unit tests for `handle_view_tasks()` in `tests/unit/test_handlers.py`: Mock print, test empty list message, test formatted output with tasks

**Checkpoint**: At this point, User Stories 1 AND 2 work together (add + view = MVP!)

---

## Phase 5: CLI Menu System (Blocking for all remaining User Stories)

**Goal**: Main menu loop that routes to operation handlers

**Independent Test**: Launch app → See menu → Select option → Operation executes → Return to menu → Select "Exit" → Clean exit

**Spec Reference**: FR-013, FR-014, FR-015, FR-016, FR-017, FR-020, FR-025, FR-026, FR-027
**Plan Reference**: Section "Main Menu Loop", "Application Entry Point"

### Menu Infrastructure

- [ ] T025 Implement `display_welcome() -> None` in `src/cli/menu.py`: Print welcome message with data loss warning
- [ ] T026 [P] Implement `display_menu() -> None` in `src/cli/menu.py`: Print menu with 6 options (Add, View, Update, Delete, Mark, Exit)
- [ ] T027 [P] Implement `display_farewell() -> None` in `src/cli/menu.py`: Print farewell message confirming data loss
- [ ] T028 Implement `get_menu_choice() -> int` in `src/cli/menu.py`: Read input, validate numeric 1-6, return choice or 0 if invalid, display error "Invalid option. Please select a valid menu option (1-6)" or "Invalid input. Please enter a numeric value"
- [ ] T029 Implement `run_menu_loop(task_manager: TaskManager) -> None` in `src/cli/menu.py`: Loop displaying menu, get choice, route to handlers (1→add, 2→view, 6→break), prompt "Press Enter to continue" after each operation
- [ ] T030 Implement `main()` in `src/todo_app.py`: Initialize TaskManager, call display_welcome(), call run_menu_loop(), call display_farewell(), sys.exit(0)

### Unit Tests for Menu System

- [ ] T031 [P] Write unit tests for `get_menu_choice()` in `tests/unit/test_menu.py`: Mock input, test valid choices (1-6), invalid numeric (0, 7), non-numeric ("abc"), verify error messages
- [ ] T032 [P] Write integration test for full menu loop in `tests/integration/test_app_integration.py`: Mock input sequence (add → view → exit), verify operations execute and return to menu

**Checkpoint**: Menu system functional - remaining user stories can now be accessed via menu

---

## Phase 6: User Story 3 - Update Task Title (Priority: P2)

**Goal**: Users can modify an existing task's title by ID

**Independent Test**: Add task → Select "Update Task" → Enter ID and new title → See "✓ Task updated successfully" → View list to confirm change

**Spec Reference**: User Story 3 (lines 62-77), FR-005, FR-019, FR-021, FR-022, FR-023
**Plan Reference**: Section "Update Task Title (Update)"

### Implementation for User Story 3

- [ ] T033 [US3] Implement `TaskManager.update_task(task_id: int, new_title: str) -> bool` in `src/services/task_manager.py`: Validate new_title, check task exists, update title, return True/False
- [ ] T034 [US3] Implement `get_task_id(task_manager: TaskManager) -> int | None` in `src/cli/handlers.py`: Read input, validate numeric, check exists with task_manager.task_exists(), return ID or None, display error "Task with ID X not found" or "Invalid input. Please enter a numeric task ID"
- [ ] T035 [US3] Implement `handle_update_task(task_manager: TaskManager) -> None` in `src/cli/handlers.py`: Call get_task_id(), if None return, display current title, call get_task_title() for new title, call task_manager.update_task(), display success "✓ Task updated successfully" or error
- [ ] T036 [US3] Update `run_menu_loop()` in `src/cli/menu.py`: Add routing for option 3 → handle_update_task()

### Unit Tests for User Story 3

- [ ] T037 [P] [US3] Write unit tests for `update_task()` in `tests/unit/test_task_manager.py`: Test valid update, non-existent ID, empty title, verify title changes
- [ ] T038 [P] [US3] Write unit tests for `handle_update_task()` in `tests/unit/test_handlers.py`: Mock input/print, test successful update, test non-existent ID, test empty new title

**Checkpoint**: User Story 3 complete - users can now add, view, and update tasks

---

## Phase 7: User Story 4 - Delete Task (Priority: P2)

**Goal**: Users can remove tasks by ID

**Independent Test**: Add 3 tasks → Select "Delete Task" → Enter ID 2 → See "✓ Task deleted successfully" → View list to confirm deletion (IDs 1 and 3 remain)

**Spec Reference**: User Story 4 (lines 80-95), FR-006, FR-010, FR-019, FR-021, FR-022, FR-023
**Plan Reference**: Section "Delete Task (Delete)"

### Implementation for User Story 4

- [ ] T039 [US4] Implement `TaskManager.delete_task(task_id: int) -> bool` in `src/services/task_manager.py`: Check task exists, delete from self.tasks (del self.tasks[task_id]), DO NOT decrement next_id, return True/False
- [ ] T040 [US4] Implement `handle_delete_task(task_manager: TaskManager) -> None` in `src/cli/handlers.py`: Call get_task_id(), if None return, call task_manager.delete_task(), display success "✓ Task deleted successfully" or error "Task with ID X not found"
- [ ] T041 [US4] Update `run_menu_loop()` in `src/cli/menu.py`: Add routing for option 4 → handle_delete_task()

### Unit Tests for User Story 4

- [ ] T042 [P] [US4] Write unit tests for `delete_task()` in `tests/unit/test_task_manager.py`: Test valid delete, non-existent ID, verify ID not reused (add-delete-add sequence), verify remaining tasks unchanged
- [ ] T043 [P] [US4] Write unit tests for `handle_delete_task()` in `tests/unit/test_handlers.py`: Mock input/print, test successful delete, test non-existent ID

**Checkpoint**: User Story 4 complete - full CRUD operations (add, view, update, delete) functional

---

## Phase 8: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status

**Independent Test**: Add task → Select "Mark Task Complete/Incomplete" → Enter ID → Select "Mark as Complete" → See "✓ Task marked as complete" → View list to see status "Complete"

**Spec Reference**: User Story 5 (lines 98-113), FR-007, FR-008, FR-012, FR-019, FR-021, FR-022
**Plan Reference**: Section "Mark Complete (Update)", "Mark Incomplete (Update)"

### Implementation for User Story 5

- [ ] T044 [P] [US5] Implement `TaskManager.mark_complete(task_id: int) -> bool` in `src/services/task_manager.py`: Check task exists, set status to STATUS_COMPLETE, return True/False
- [ ] T045 [P] [US5] Implement `TaskManager.mark_incomplete(task_id: int) -> bool` in `src/services/task_manager.py`: Check task exists, set status to STATUS_INCOMPLETE, return True/False
- [ ] T046 [US5] Implement `handle_mark_task(task_manager: TaskManager) -> None` in `src/cli/handlers.py`: Call get_task_id(), if None return, display current status, prompt for choice (1=Complete, 2=Incomplete), call mark_complete() or mark_incomplete(), display success "✓ Task marked as complete/incomplete" or error
- [ ] T047 [US5] Update `run_menu_loop()` in `src/cli/menu.py`: Add routing for option 5 → handle_mark_task()

### Unit Tests for User Story 5

- [ ] T048 [P] [US5] Write unit tests for `mark_complete()` and `mark_incomplete()` in `tests/unit/test_task_manager.py`: Test status transitions, non-existent ID, toggle complete→incomplete→complete
- [ ] T049 [P] [US5] Write unit tests for `handle_mark_task()` in `tests/unit/test_handlers.py`: Mock input/print, test mark complete, test mark incomplete, test non-existent ID

**Checkpoint**: All 5 user stories complete - full Phase I functionality implemented

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories, edge cases, and final validation

### Edge Case Handling

- [ ] T050 [P] Add edge case handling to `handle_view_tasks()`: Display "No tasks found" for empty list (already in T021 format_task_list)
- [ ] T051 [P] Add edge case handling to `handle_delete_task()`: Check is_empty(), display "Task list is empty. No tasks to delete." before prompting for ID
- [ ] T052 [P] Add edge case handling to `handle_update_task()`: Check is_empty(), display "Task list is empty. No tasks to update." before prompting for ID
- [ ] T053 [P] Add edge case handling to `handle_mark_task()`: Check is_empty(), display "Task list is empty. No tasks to mark." before prompting for ID

### Input Validation Enhancement

- [ ] T054 Enhance `get_task_title()`: Add max length validation (200 chars), display error "Task title too long (max 200 characters)" if exceeded
- [ ] T055 [P] Add error handling to `get_menu_choice()`: Ensure try/except catches ValueError for int() conversion

### Documentation

- [ ] T056 [P] Add docstrings to all functions in `src/models/task.py`: Google-style docstrings with Args, Returns, description
- [ ] T057 [P] Add docstrings to all methods in `src/services/task_manager.py`: Google-style docstrings with Args, Returns, description
- [ ] T058 [P] Add docstrings to all functions in `src/cli/menu.py` and `src/cli/handlers.py`: Google-style docstrings with Args, Returns, description

### Type Hints

- [ ] T059 [P] Add type hints to all functions in `src/models/task.py`: Use `dict[str, int | str]`, `bool`, `str`, `int`
- [ ] T060 [P] Add type hints to all methods in `src/services/task_manager.py`: Use `dict`, `list[dict]`, `bool`, `int | None`
- [ ] T061 [P] Add type hints to all functions in `src/cli/`: Use `str`, `int`, `None`, `TaskManager`

### Final Integration Tests

- [ ] T062 Write integration test for add→view workflow in `tests/integration/test_app_integration.py`: Mock input sequence, verify task appears in view
- [ ] T063 [P] Write integration test for add→update→view workflow in `tests/integration/test_app_integration.py`: Mock input sequence, verify updated title in view
- [ ] T064 [P] Write integration test for add→delete→view workflow in `tests/integration/test_app_integration.py`: Mock input sequence, verify task removed from view
- [ ] T065 [P] Write integration test for add→mark complete→view workflow in `tests/integration/test_app_integration.py`: Mock input sequence, verify status changes in view
- [ ] T066 [P] Write integration test for all 5 operations in sequence: Add 3 tasks → View → Update task 2 → Delete task 1 → Mark task 3 complete → View final state

### Code Quality

- [ ] T067 Run pytest with coverage: `pytest tests/ -v --cov=src --cov-report=term-missing`, verify >80% coverage
- [ ] T068 [P] Run linting (if ruff available): `ruff check src/ tests/`, fix any violations
- [ ] T069 [P] Run type checking (if mypy available): `mypy src/ --strict`, fix any type errors
- [ ] T070 Manual PEP 8 review: Check indentation (4 spaces), line length (<100 chars), naming conventions (snake_case)

### Final Validation

- [ ] T071 Manual testing: Run application, execute all 5 operations, verify menu loop, verify exit, verify all error messages display correctly
- [ ] T072 Verify quickstart.md instructions: Follow `quickstart.md` to run application and tests, verify all commands work
- [ ] T073 Cross-platform testing: Test on Windows, macOS, or Linux (at least 2 platforms), verify no platform-specific issues

**Checkpoint**: Phase I complete and production-ready

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies - start immediately
- **Phase 2 (Foundational)**: Depends on Phase 1 - BLOCKS all user stories
- **Phase 3 (US1 - Add Task)**: Depends on Phase 2
- **Phase 4 (US2 - View Tasks)**: Depends on Phase 2, optionally Phase 3 for testing
- **Phase 5 (Menu System)**: Depends on Phase 3 and 4 (needs add and view handlers to test menu)
- **Phase 6 (US3 - Update)**: Depends on Phase 2 and Phase 5 (needs menu routing)
- **Phase 7 (US4 - Delete)**: Depends on Phase 2 and Phase 5 (needs menu routing)
- **Phase 8 (US5 - Mark)**: Depends on Phase 2 and Phase 5 (needs menu routing)
- **Phase 9 (Polish)**: Depends on Phases 1-8 complete

### User Story Dependencies

- **US1 (Add Task)**: Independent after Foundational
- **US2 (View Tasks)**: Independent after Foundational (but pairs well with US1 for testing)
- **US3 (Update Task)**: Needs menu system (Phase 5)
- **US4 (Delete Task)**: Needs menu system (Phase 5)
- **US5 (Mark Complete)**: Needs menu system (Phase 5)

### Critical Path

```
Setup (T001-T003)
   ↓
Foundational (T004-T014)
   ↓
├─→ US1: Add Task (T015-T019) ─┐
└─→ US2: View Tasks (T020-T024) ┘
       ↓
   Menu System (T025-T032)
       ↓
├─→ US3: Update (T033-T038)
├─→ US4: Delete (T039-T043)
└─→ US5: Mark (T044-T049)
       ↓
   Polish (T050-T073)
```

### Parallel Opportunities

**Phase 1**: T002 and T003 can run in parallel
**Phase 2**: T004-T007 (models), T011-T014 (tests) can all run in parallel after T008-T010
**Phase 3**: T018-T019 (tests) can run in parallel with each other
**Phase 4**: T023-T024 (tests) can run in parallel with each other
**Phase 9**: Most polish tasks (T050-T061, T063-T066, T068-T069) can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# After T008-T010 (TaskManager core), launch in parallel:
Task T004: Define constants in task.py
Task T005: Implement validate_title() in task.py
Task T006: Implement create_task() in task.py
Task T007: Implement is_valid_status() in task.py
Task T011: Write tests for validate_title()
Task T012: Write tests for create_task()
Task T013: Write tests for TaskManager.__init__()
Task T014: Write tests for task_exists() and is_empty()
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T014)
3. Complete Phase 3: Add Task (T015-T019)
4. Complete Phase 4: View Tasks (T020-T024)
5. **STOP and VALIDATE**: Test add and view operations manually
6. **DEMO READY**: You have a basic working todo app!

### Full Phase I (All 5 User Stories)

1. Complete MVP (Phases 1-4)
2. Complete Phase 5: Menu System (T025-T032)
3. Complete Phase 6: Update Task (T033-T038)
4. Complete Phase 7: Delete Task (T039-T043)
5. Complete Phase 8: Mark Complete (T044-T049)
6. Complete Phase 9: Polish (T050-T073)
7. **PRODUCTION READY**: Full Phase I specification implemented

### Incremental Testing Strategy

- After Phase 2: Run unit tests for foundation (T011-T014)
- After Phase 3: Test add task operation manually + unit tests (T018-T019)
- After Phase 4: Test add→view workflow + unit tests (T023-T024)
- After Phase 5: Test full menu navigation + integration test (T032)
- After Phase 6-8: Test each operation via menu + unit tests
- After Phase 9: Run full test suite + manual validation (T067, T071-T073)

---

## Task Summary

**Total Tasks**: 73

### By Phase:
- Phase 1 (Setup): 3 tasks
- Phase 2 (Foundational): 11 tasks
- Phase 3 (US1 - Add): 5 tasks
- Phase 4 (US2 - View): 5 tasks
- Phase 5 (Menu): 8 tasks
- Phase 6 (US3 - Update): 6 tasks
- Phase 7 (US4 - Delete): 5 tasks
- Phase 8 (US5 - Mark): 6 tasks
- Phase 9 (Polish): 24 tasks

### By User Story:
- US1 (Add Task): 5 tasks (T015-T019)
- US2 (View Tasks): 5 tasks (T020-T024)
- US3 (Update Task): 6 tasks (T033-T038)
- US4 (Delete Task): 5 tasks (T039-T043)
- US5 (Mark Complete): 6 tasks (T044-T049)
- Infrastructure: 46 tasks (Setup, Foundational, Menu, Polish)

### Parallel Opportunities:
- 42 tasks marked [P] can run in parallel with other tasks in their phase
- All user stories (US1-US5) can be worked on in parallel after Menu System is complete

### Independent Test Criteria:
- US1: Can add task and see confirmation
- US2: Can view all tasks in formatted list
- US3: Can update task title by ID
- US4: Can delete task by ID
- US5: Can mark task complete/incomplete by ID

### Suggested MVP Scope:
- Phases 1-4 (T001-T024): Setup + Foundation + Add + View = 24 tasks
- Delivers core value: Add tasks and view them
- Estimated: 1-2 days of focused work

---

## Notes

- [P] tasks = different files, no dependencies within their phase
- [US#] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- Unit tests should be run after implementing the functions they test
- Integration tests should be run after all components are integrated
- Commit after each task or logical group of tasks
- Stop at any checkpoint to validate functionality
- All file paths are exact and relative to repository root

---

**Tasks Status**: ✅ COMPLETE - Ready for Implementation
**Total Implementation Tasks**: 73
**MVP Tasks**: 24 (Phases 1-4)
**Full Phase I Tasks**: 73 (All Phases)
