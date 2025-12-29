# Todo Console Application - Quick Reference

---

## Run the Application

```bash
python src/todo_app.py
```

---

## Menu Options

| Key | Operation | Description |
|-----|-----------|-------------|
| 1 | Add Task | Create new task with title |
| 2 | View Task List | Display all tasks in table format |
| 3 | Update Task | Modify existing task title |
| 4 | Delete Task | Remove task from list |
| 5 | Mark Task | Toggle complete/incomplete status |
| 6 | Exit | Quit application (data lost) |

---

## Common Operations

### Add Your First Task
```
Enter your choice (1-6): 1
Enter task title: Buy groceries
✓ Task added successfully: [1] Buy groceries
```

### View All Tasks
```
Enter your choice (1-6): 2
ID    | Title                | Status
------|----------------------|------------
1     | Buy groceries        | Incomplete
Total: 1 task
```

### Mark Task Complete
```
Enter your choice (1-6): 5
Enter task ID: 1
Options:
1. Mark as Complete
2. Mark as Incomplete
Enter your choice (1-2): 1
✓ Task marked as complete
```

---

## Input Rules

### Task Title
- ✅ Must be non-empty
- ✅ Max 200 characters
- ⚠️ Whitespace trimmed automatically

### Task ID
- ✅ Must be numeric
- ✅ Must exist in list
- ⚠️ Check with "View Task List" first

### Menu Choice
- ✅ Enter number 1-6
- ⚠️ Press Enter after typing

---

## Error Messages

| Message | Meaning | Solution |
|---------|---------|----------|
| Task title cannot be empty | Empty title entered | Enter non-empty title |
| Task title too long | >200 characters | Shorten title |
| Task with ID X not found | Invalid task ID | View list to find valid ID |
| Invalid input. Please enter a numeric value | Non-numeric input | Enter number only |
| Task list is empty | No tasks exist | Add task first |

---

## Tips

1. **Start Simple**: Add a few tasks first to get familiar
2. **View Often**: Use option 2 to see all your tasks
3. **Task IDs**: Remember, IDs are never reused even after deletion
4. **Data Loss**: All data is lost when you exit (by design)
5. **Keyboard Interrupt**: Press Ctrl+C to exit anytime

---

## File Structure

```
src/
├── todo_app.py          # Start here - main entry point
├── models/task.py       # Task data structure
├── services/            # Business logic
└── cli/                 # User interface
```

---

## Testing

```bash
# Run automated tests
python test_basic_functionality.py

# Expected output:
# [PASS] Task model tests passed
# [PASS] TaskManager tests passed
# [PASS] Edge case tests passed
# [SUCCESS] ALL TESTS PASSED
```

---

## Troubleshooting

### Application won't start
```bash
# Check Python version (need 3.11+)
python --version

# Make sure you're in the project root
cd "D:\Mahnoor\Q4 Agentic AI\hackathon-II-ToDo-Lists"

# Run from repository root
python src/todo_app.py
```

### Can't see my tasks
- Tasks are **in-memory only**
- All data lost when application exits
- This is by design for Phase I

### Unicode errors (Windows)
- Normal on some Windows consoles
- Checkmarks may show as boxes
- Functionality not affected

---

## Key Features

- ✅ **Zero Setup** - No installation, no config
- ✅ **Zero Dependencies** - Python standard library only
- ✅ **Fast** - All operations complete instantly
- ✅ **Simple** - Easy to learn, intuitive menu
- ✅ **Clean** - Clear messages, good error handling

---

## Limitations

- ❌ **No Persistence** - Data lost on exit
- ❌ **No File Storage** - In-memory only
- ❌ **Single User** - No multi-user support
- ❌ **Console Only** - No GUI
- ❌ **Basic Features** - No priorities, due dates, etc.

*These are intentional Phase I constraints. Future phases will add persistence, multi-user support, web UI, and more.*

---

## Quick Example Session

```
1. Add task "Buy groceries"        → Task ID 1
2. Add task "Write report"         → Task ID 2
3. View tasks                      → See both tasks
4. Mark task 1 complete            → Status: Complete
5. Delete task 2                   → Task removed
6. View tasks                      → Only task 1 remains
7. Exit                            → All data lost
```

---

## Need More Help?

- **Full Guide**: See `README.md`
- **Implementation Details**: See `IMPLEMENTATION_SUMMARY.md`
- **Specification**: See `specs/001-local-file-todo/spec.md`
- **Developer Guide**: See `specs/001-local-file-todo/quickstart.md`

---

## Status

✅ **Phase I Complete**
✅ **All Tests Passing**
✅ **Ready for Use**

**Run now**: `python src/todo_app.py`

---

*Last Updated: 2025-12-29*
*Version: 1.0.0*
*Phase: I - In-Memory Console Application*
