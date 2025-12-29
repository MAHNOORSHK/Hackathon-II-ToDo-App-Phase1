"""CLI operation handlers for task management.

This module contains handlers for all user operations.
"""

from src.services.task_manager import TaskManager


def get_task_title() -> str:
    """Prompt user for task title with validation.

    Returns:
        Valid task title (non-empty after trim)

    Note:
        Loops until valid title is provided
    """
    while True:
        title = input("Enter task title: ").strip()
        if len(title) == 0:
            print("[ERROR] Task title cannot be empty")
            continue
        if len(title) > 200:
            print("[ERROR] Task title too long (max 200 characters)")
            continue
        return title


def get_task_id(task_manager: TaskManager) -> int | None:
    """Prompt user for task ID with validation.

    Args:
        task_manager: TaskManager instance to check task existence

    Returns:
        Valid task ID if found, None if invalid or not found
    """
    if task_manager.is_empty():
        print("[ERROR] Task list is empty. No tasks available.")
        return None

    try:
        task_id_str = input("Enter task ID: ").strip()
        task_id = int(task_id_str)

        if not task_manager.task_exists(task_id):
            print(f"[ERROR] Task with ID {task_id} not found")
            return None

        return task_id
    except ValueError:
        print("[ERROR] Invalid input. Please enter a numeric task ID")
        return None


def format_task_list(tasks: list[dict[str, int | str]]) -> str:
    """Format task list for display.

    Args:
        tasks: List of task dictionaries

    Returns:
        Formatted string with task table
    """
    if len(tasks) == 0:
        return "No tasks found. Your task list is empty."

    lines = ["--- Task List ---"]
    lines.append(f"{'ID':<5} | {'Title':<40} | {'Status':<12}")
    lines.append("-" * 62)

    for task in tasks:
        task_id = task["id"]
        title = task["title"]
        status = task["status"]

        # Truncate title if too long for display
        if len(str(title)) > 40:
            title = str(title)[:37] + "..."

        lines.append(f"{task_id:<5} | {title:<40} | {status:<12}")

    lines.append(f"\nTotal: {len(tasks)} task{'s' if len(tasks) != 1 else ''}")
    return "\n".join(lines)


def handle_add_task(task_manager: TaskManager) -> None:
    """Handle adding a new task.

    Args:
        task_manager: TaskManager instance
    """
    print("\n--- Add New Task ---")
    title = get_task_title()

    try:
        task = task_manager.add_task(title)
        print(f"[SUCCESS] Task added successfully: [{task['id']}] {task['title']}")
    except ValueError as e:
        print(f"[ERROR] {e}")


def handle_view_tasks(task_manager: TaskManager) -> None:
    """Handle viewing all tasks.

    Args:
        task_manager: TaskManager instance
    """
    print()
    tasks = task_manager.get_all_tasks()
    output = format_task_list(tasks)
    print(output)


def handle_update_task(task_manager: TaskManager) -> None:
    """Handle updating a task's title.

    Args:
        task_manager: TaskManager instance
    """
    print("\n--- Update Task ---")

    task_id = get_task_id(task_manager)
    if task_id is None:
        return

    # Show current title
    task = task_manager.get_task(task_id)
    if task:
        print(f"Current title: {task['title']}")

    new_title = get_task_title()

    if task_manager.update_task(task_id, new_title):
        print("[SUCCESS] Task updated successfully")
    else:
        print("[ERROR] Failed to update task")


def handle_delete_task(task_manager: TaskManager) -> None:
    """Handle deleting a task.

    Args:
        task_manager: TaskManager instance
    """
    print("\n--- Delete Task ---")

    task_id = get_task_id(task_manager)
    if task_id is None:
        return

    if task_manager.delete_task(task_id):
        print("[SUCCESS] Task deleted successfully")
    else:
        print(f"[ERROR] Task with ID {task_id} not found")


def handle_mark_task(task_manager: TaskManager) -> None:
    """Handle marking a task complete or incomplete.

    Args:
        task_manager: TaskManager instance
    """
    print("\n--- Mark Task Complete/Incomplete ---")

    task_id = get_task_id(task_manager)
    if task_id is None:
        return

    # Show current status
    task = task_manager.get_task(task_id)
    if task:
        print(f"Current status: {task['status']}")

    print("\nOptions:")
    print("1. Mark as Complete")
    print("2. Mark as Incomplete")

    while True:
        try:
            choice_str = input("Enter your choice (1-2): ").strip()
            choice = int(choice_str)

            if choice == 1:
                if task_manager.mark_complete(task_id):
                    print("[SUCCESS] Task marked as complete")
                else:
                    print("[ERROR] Failed to mark task complete")
                break
            elif choice == 2:
                if task_manager.mark_incomplete(task_id):
                    print("[SUCCESS] Task marked as incomplete")
                else:
                    print("[ERROR] Failed to mark task incomplete")
                break
            else:
                print("[ERROR] Invalid option. Please select 1 or 2")
        except ValueError:
            print("[ERROR] Invalid input. Please enter a numeric value (1 or 2)")
