"""CLI menu system for the todo application.

This module handles menu display and navigation.
"""

from src.services.task_manager import TaskManager
from src.cli.handlers import (
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_delete_task,
    handle_mark_task
)


def display_welcome() -> None:
    """Display welcome message at application startup."""
    print("=" * 60)
    print("=== Welcome to Todo Console Application ===")
    print("=" * 60)
    print("All data is stored in memory and will be lost when you exit.")
    print()


def display_menu() -> None:
    """Display main menu options."""
    print("\nMain Menu:")
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")


def display_farewell() -> None:
    """Display farewell message at application exit."""
    print("\n" + "=" * 60)
    print("Thank you for using Todo Console Application!")
    print("All data will be lost as this is an in-memory application.")
    print("Goodbye!")
    print("=" * 60)


def get_menu_choice() -> int:
    """Prompt user for menu choice with validation.

    Returns:
        Valid menu choice (1-6), or 0 if invalid
    """
    try:
        choice_str = input("\nEnter your choice (1-6): ").strip()
        choice = int(choice_str)

        if choice < 1 or choice > 6:
            print("[ERROR] Invalid option. Please select a valid menu option (1-6)")
            return 0

        return choice
    except ValueError:
        print("[ERROR] Invalid input. Please enter a numeric value")
        return 0


def run_menu_loop(task_manager: TaskManager) -> None:
    """Run the main menu loop.

    Args:
        task_manager: TaskManager instance

    Note:
        Loops until user selects Exit (option 6)
    """
    while True:
        display_menu()
        choice = get_menu_choice()

        # Handle invalid choice
        if choice == 0:
            continue

        # Route to appropriate handler
        if choice == 1:
            handle_add_task(task_manager)
        elif choice == 2:
            handle_view_tasks(task_manager)
        elif choice == 3:
            handle_update_task(task_manager)
        elif choice == 4:
            handle_delete_task(task_manager)
        elif choice == 5:
            handle_mark_task(task_manager)
        elif choice == 6:
            break

        # Prompt to continue (except for exit)
        if choice != 6:
            input("\nPress Enter to continue...")
