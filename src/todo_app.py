"""Todo Console Application - Main Entry Point.

Phase I: In-Memory Console Todo Application

This is a single-user, menu-driven console application for managing tasks.
All data is stored in memory and will be lost when the application exits.
"""

import sys
from src.services.task_manager import TaskManager
from src.cli.menu import display_welcome, display_farewell, run_menu_loop


def main() -> None:
    """Main application entry point.

    Initializes the task manager, displays welcome message,
    runs the menu loop, and exits cleanly.
    """
    # Initialize task manager
    task_manager = TaskManager()

    # Display welcome message
    display_welcome()

    try:
        # Run main menu loop
        run_menu_loop(task_manager)
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\nApplication interrupted by user.")
    finally:
        # Display farewell message
        display_farewell()

    # Exit cleanly
    sys.exit(0)


if __name__ == "__main__":
    main()
