"""Task data model and validation functions.

This module defines the task entity structure and validation logic
for the in-memory todo application.
"""

# Task status constants
STATUS_COMPLETE = "Complete"
STATUS_INCOMPLETE = "Incomplete"
MAX_TITLE_LENGTH = 200


def validate_title(title: str) -> bool:
    """Validate task title meets requirements.

    Args:
        title: Raw title string from user input

    Returns:
        True if valid, False otherwise

    Rules:
        - Non-empty after strip()
        - Max 200 characters
    """
    trimmed = title.strip()
    return len(trimmed) > 0 and len(trimmed) <= MAX_TITLE_LENGTH


def create_task(task_id: int, title: str) -> dict[str, int | str]:
    """Create a new task dictionary.

    Args:
        task_id: Unique task identifier
        title: Task description (will be trimmed)

    Returns:
        Task dictionary with id, title, and default status
    """
    return {
        "id": task_id,
        "title": title.strip(),
        "status": STATUS_INCOMPLETE
    }


def is_valid_status(status: str) -> bool:
    """Validate status is a valid value.

    Args:
        status: Status string to validate

    Returns:
        True if valid, False otherwise
    """
    return status in [STATUS_COMPLETE, STATUS_INCOMPLETE]
