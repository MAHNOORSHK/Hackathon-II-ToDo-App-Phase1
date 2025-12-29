"""TaskManager service for managing in-memory task collection.

This module contains the business logic for all task operations.
"""

from src.models.task import create_task, validate_title, STATUS_COMPLETE, STATUS_INCOMPLETE


class TaskManager:
    """Manages the in-memory collection of tasks."""

    def __init__(self) -> None:
        """Initialize TaskManager with empty task storage.

        State:
            tasks: Dictionary mapping task IDs to task dictionaries
            next_id: Counter for generating sequential IDs
        """
        self.tasks: dict[int, dict[str, int | str]] = {}
        self.next_id: int = 1

    def task_exists(self, task_id: int) -> bool:
        """Check if task ID exists in storage.

        Args:
            task_id: Task ID to check

        Returns:
            True if task exists, False otherwise
        """
        return task_id in self.tasks

    def is_empty(self) -> bool:
        """Check if task list is empty.

        Returns:
            True if no tasks exist, False otherwise
        """
        return len(self.tasks) == 0

    def add_task(self, title: str) -> dict[str, int | str]:
        """Add a new task with the given title.

        Args:
            title: Task description

        Returns:
            Created task dictionary

        Raises:
            ValueError: If title is invalid (empty after trim)
        """
        if not validate_title(title):
            raise ValueError("Task title cannot be empty or exceed maximum length")

        task_id = self.next_id
        self.next_id += 1

        task = create_task(task_id, title)
        self.tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> dict[str, int | str] | None:
        """Retrieve task by ID.

        Args:
            task_id: Unique task identifier

        Returns:
            Task dictionary if found, None otherwise
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> list[dict[str, int | str]]:
        """Get all tasks sorted by ID.

        Returns:
            List of all task dictionaries sorted by ID
        """
        return sorted(self.tasks.values(), key=lambda t: t["id"])

    def update_task(self, task_id: int, new_title: str) -> bool:
        """Update an existing task's title.

        Args:
            task_id: Task ID to update
            new_title: New task description

        Returns:
            True if updated successfully, False if task not found or title invalid
        """
        if not validate_title(new_title):
            return False

        if not self.task_exists(task_id):
            return False

        self.tasks[task_id]["title"] = new_title.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: Task ID to delete

        Returns:
            True if deleted successfully, False if task not found

        Note:
            Task IDs are never reused (next_id is not decremented)
        """
        if not self.task_exists(task_id):
            return False

        del self.tasks[task_id]
        return True

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete.

        Args:
            task_id: Task ID to mark

        Returns:
            True if marked successfully, False if task not found
        """
        if not self.task_exists(task_id):
            return False

        self.tasks[task_id]["status"] = STATUS_COMPLETE
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: Task ID to mark

        Returns:
            True if marked successfully, False if task not found
        """
        if not self.task_exists(task_id):
            return False

        self.tasks[task_id]["status"] = STATUS_INCOMPLETE
        return True
