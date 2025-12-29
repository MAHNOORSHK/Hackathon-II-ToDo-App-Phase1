# Quick Start: Phase I - In-Memory Console Todo Application

**Feature**: 001-local-file-todo
**Date**: 2025-12-29
**Phase**: Phase 1 - Development Setup

---

## Prerequisites

### Required
- **Python 3.11+**: Download from [python.org](https://www.python.org/downloads/)
  - Verify: `python --version` (should show 3.11 or higher)

### Optional (Recommended)
- **pytest**: For running tests with better output
  - Install: `pip install pytest pytest-cov`
- **ruff**: For code linting
  - Install: `pip install ruff`
- **mypy**: For type checking
  - Install: `pip install mypy`

**Note**: The application itself has **zero dependencies** (Python standard library only). Optional tools are for development quality checks only.

---

## Project Structure

```
hackathon-II-ToDo-Lists/
├── src/                      # Application source code
│   ├── todo_app.py           # Main entry point
│   ├── models/
│   │   └── task.py           # Task data model
│   ├── services/
│   │   └── task_manager.py   # Business logic
│   └── cli/
│       ├── menu.py           # Menu display and navigation
│       └── handlers.py       # Operation handlers
│
├── tests/                    # Test suite
│   ├── unit/
│   │   ├── test_task.py
│   │   ├── test_task_manager.py
│   │   └── test_handlers.py
│   └── integration/
│       └── test_app_integration.py
│
└── specs/001-local-file-todo/  # Documentation
    ├── spec.md               # Feature specification
    ├── plan.md               # Implementation plan
    ├── data-model.md         # Data structures
    └── quickstart.md         # This file
```

---

## Running the Application

### Standard Execution

From the repository root:

```bash
python src/todo_app.py
```

**Expected Output**:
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

### Platform-Specific Notes

**Windows (Command Prompt)**:
```cmd
python src\todo_app.py
```

**Windows (PowerShell)**:
```powershell
python src/todo_app.py
```

**macOS/Linux**:
```bash
python3 src/todo_app.py
```

---

## Using the Application

### Basic Workflow

1. **Add a Task** (Option 1):
   ```
   Enter your choice (1-6): 1
   Enter task title: Buy groceries
   ✓ Task added successfully: [1] Buy groceries
   ```

2. **View Tasks** (Option 2):
   ```
   Enter your choice (1-6): 2
   --- Task List ---
   ID | Title          | Status
   ---|----------------|------------
   1  | Buy groceries  | Incomplete
   Total: 1 tasks
   ```

3. **Mark Complete** (Option 5):
   ```
   Enter your choice (1-6): 5
   Enter task ID: 1
   Options:
   1. Mark as Complete
   2. Mark as Incomplete
   Enter your choice (1-2): 1
   ✓ Task marked as complete
   ```

4. **Exit Application** (Option 6):
   ```
   Enter your choice (1-6): 6
   Thank you for using Todo Console Application!
   All data will be lost as this is an in-memory application.
   Goodbye!
   ```

---

## Running Tests

### With pytest (Recommended)

**Run all tests**:
```bash
pytest tests/ -v
```

**Run with coverage**:
```bash
pytest tests/ -v --cov=src --cov-report=term-missing
```

**Run specific test file**:
```bash
pytest tests/unit/test_task_manager.py -v
```

**Run specific test**:
```bash
pytest tests/unit/test_task_manager.py::test_add_task_success -v
```

### With unittest (Built-in)

**Run all tests**:
```bash
python -m unittest discover tests/ -v
```

**Run specific test file**:
```bash
python -m unittest tests.unit.test_task_manager -v
```

### Expected Test Output

```
tests/unit/test_task.py::test_create_task_valid PASSED          [ 10%]
tests/unit/test_task.py::test_validate_title_empty PASSED       [ 20%]
tests/unit/test_task_manager.py::test_add_task_success PASSED   [ 30%]
tests/unit/test_task_manager.py::test_get_all_tasks PASSED      [ 40%]
...

========== 25 passed in 0.34s ==========

Coverage Report:
Name                          Stmts   Miss  Cover   Missing
-----------------------------------------------------------
src/models/task.py               15      0   100%
src/services/task_manager.py     45      2    95%   78, 92
src/cli/menu.py                  30      1    96%   45
src/cli/handlers.py              60      3    95%   102, 156, 189
-----------------------------------------------------------
TOTAL                           150      6    96%
```

---

## Development Workflow

### 1. Make Changes

Edit files in `src/` directory:
- `src/models/task.py` — Task data model and validation
- `src/services/task_manager.py` — Business logic
- `src/cli/menu.py` — Menu system
- `src/cli/handlers.py` — Operation handlers
- `src/todo_app.py` — Main entry point

### 2. Run Application

```bash
python src/todo_app.py
```

Test changes interactively through the menu system.

### 3. Run Tests

```bash
pytest tests/ -v --cov=src
```

Ensure all tests pass and coverage stays >80%.

### 4. Check Code Quality

**Linting** (if ruff installed):
```bash
ruff check src/ tests/
```

**Type Checking** (if mypy installed):
```bash
mypy src/ --strict
```

**Manual PEP 8 Review** (if no linters):
- Check indentation (4 spaces)
- Check line length (<100 characters)
- Check naming conventions (snake_case for functions/variables)

### 5. Commit Changes

```bash
git add src/ tests/
git commit -m "Implement [feature/fix description]"
```

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'src'`

**Cause**: Running script from wrong directory or PYTHONPATH not set.

**Solution 1** — Run from repository root:
```bash
cd /path/to/hackathon-II-ToDo-Lists
python src/todo_app.py
```

**Solution 2** — Add to PYTHONPATH:
```bash
export PYTHONPATH="${PYTHONPATH}:/path/to/hackathon-II-ToDo-Lists"
python src/todo_app.py
```

### Issue: `python: command not found`

**Cause**: Python not installed or not in PATH.

**Solution**:
1. Install Python 3.11+ from [python.org](https://www.python.org/downloads/)
2. On macOS/Linux, try `python3` instead of `python`
3. Verify installation: `python --version`

### Issue: Tests fail with import errors

**Cause**: Tests running from wrong directory.

**Solution** — Run from repository root:
```bash
cd /path/to/hackathon-II-ToDo-Lists
pytest tests/ -v
```

### Issue: Application doesn't accept input

**Cause**: Running in non-interactive environment.

**Solution**: Ensure running in terminal/console with stdin/stdout access.

---

## Performance Tips

### For Development

- **Fast Feedback**: Use `pytest --last-failed` to run only failed tests
- **Focused Testing**: Use `pytest tests/unit/test_task_manager.py` to test specific modules
- **Coverage Focus**: Use `--cov-report=html` to generate interactive coverage report

### For Testing Edge Cases

**Test with many tasks**:
```python
# In Python REPL or test
from src.services.task_manager import TaskManager

tm = TaskManager()
for i in range(100):
    tm.add_task(f"Task {i}")

print(f"Total tasks: {len(tm.get_all_tasks())}")
```

**Test with long titles**:
```python
long_title = "A" * 200  # Exactly 200 chars (max allowed)
tm.add_task(long_title)
```

---

## Code Style Guidelines

### Naming Conventions

- **Functions/Variables**: `snake_case` (e.g., `add_task`, `task_id`)
- **Classes**: `PascalCase` (e.g., `TaskManager`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `STATUS_COMPLETE`, `MAX_TITLE_LENGTH`)

### Type Hints

Use type hints for all function signatures:

```python
def add_task(self, title: str) -> dict[str, int | str]:
    """Add new task with title."""
    # Implementation...
```

### Docstrings

Use Google-style docstrings:

```python
def get_task(self, task_id: int) -> dict[str, int | str] | None:
    """
    Retrieve task by ID.

    Args:
        task_id: Unique task identifier

    Returns:
        Task dictionary if found, None otherwise
    """
    return self.tasks.get(task_id)
```

### Error Messages

Use consistent format:
- Success: `✓ [Action] successfully` (e.g., "✓ Task added successfully")
- Error: `✗ Error: [Description]` (e.g., "✗ Error: Task title cannot be empty")

---

## Next Steps

### After Running Application

1. **Familiarize with all 5 operations**:
   - Add Task
   - View Task List
   - Update Task
   - Delete Task
   - Mark Task Complete/Incomplete

2. **Test edge cases**:
   - Empty task list
   - Non-existent task IDs
   - Empty titles
   - Long titles

3. **Review code structure**:
   - Understand separation: models → services → CLI
   - Trace a request from menu → handler → TaskManager → model

### Before Implementation

1. **Read specification**: `specs/001-local-file-todo/spec.md`
2. **Read plan**: `specs/001-local-file-todo/plan.md`
3. **Read data model**: `specs/001-local-file-todo/data-model.md`
4. **Review research decisions**: `specs/001-local-file-todo/research.md`

### During Implementation

1. **Write tests first** (TDD approach):
   - Write test for new function
   - Run test (should fail — red)
   - Implement function
   - Run test (should pass — green)
   - Refactor if needed

2. **Run tests frequently**:
   ```bash
   pytest tests/ -v --cov=src
   ```

3. **Check coverage**:
   - Target: >80% coverage
   - Focus on business logic (TaskManager)

4. **Lint and type-check**:
   ```bash
   ruff check src/ tests/
   mypy src/ --strict
   ```

---

## Useful Commands Cheat Sheet

```bash
# Run application
python src/todo_app.py

# Run all tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ -v --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_task_manager.py -v

# Run only failed tests
pytest --last-failed -v

# Lint code
ruff check src/ tests/

# Type check
mypy src/ --strict

# Generate coverage HTML report
pytest tests/ --cov=src --cov-report=html
# View at: htmlcov/index.html
```

---

## Getting Help

### Documentation

- **Feature Specification**: `specs/001-local-file-todo/spec.md`
- **Implementation Plan**: `specs/001-local-file-todo/plan.md`
- **Data Model**: `specs/001-local-file-todo/data-model.md`
- **Research Decisions**: `specs/001-local-file-todo/research.md`

### Issues

If you encounter issues:

1. Check this quickstart guide
2. Review error messages carefully
3. Verify Python version: `python --version` (must be 3.11+)
4. Ensure running from repository root
5. Check file structure matches project structure above

---

## Quick Reference: Menu Options

| Option | Operation | Description |
|--------|-----------|-------------|
| 1 | Add Task | Create new task with title |
| 2 | View Task List | Display all tasks (ID, title, status) |
| 3 | Update Task | Modify existing task's title |
| 4 | Delete Task | Remove task from list |
| 5 | Mark Task Complete/Incomplete | Toggle task completion status |
| 6 | Exit | Quit application (all data lost) |

---

## Status

**Document Status**: ✅ COMPLETE
**Application Status**: Specification and plan complete, implementation ready to begin
**Next Step**: Run `/sp.tasks` to generate detailed implementation task breakdown

---

**Document Completed By**: Claude Sonnet 4.5 (Documentation Agent)
**Completion Date**: 2025-12-29
