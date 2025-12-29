"""Basic functionality test for the Todo Console Application.

This script tests the core functionality without requiring user interaction.
"""

from src.services.task_manager import TaskManager
from src.models.task import validate_title, create_task, STATUS_COMPLETE, STATUS_INCOMPLETE


def test_task_model():
    """Test task model functions."""
    print("Testing task model...")

    # Test validate_title
    assert validate_title("Valid title") == True
    assert validate_title("") == False
    assert validate_title("   ") == False
    assert validate_title("A" * 200) == True
    assert validate_title("A" * 201) == False

    # Test create_task
    task = create_task(1, "  Test Task  ")
    assert task["id"] == 1
    assert task["title"] == "Test Task"
    assert task["status"] == STATUS_INCOMPLETE

    print("[PASS] Task model tests passed")


def test_task_manager():
    """Test TaskManager operations."""
    print("\nTesting TaskManager...")

    tm = TaskManager()

    # Test initial state
    assert tm.is_empty() == True
    assert tm.next_id == 1

    # Test add_task
    task1 = tm.add_task("Buy groceries")
    assert task1["id"] == 1
    assert task1["title"] == "Buy groceries"
    assert task1["status"] == STATUS_INCOMPLETE
    assert tm.is_empty() == False

    task2 = tm.add_task("Write report")
    assert task2["id"] == 2
    assert tm.next_id == 3

    # Test task_exists
    assert tm.task_exists(1) == True
    assert tm.task_exists(2) == True
    assert tm.task_exists(99) == False

    # Test get_task
    retrieved = tm.get_task(1)
    assert retrieved is not None
    assert retrieved["title"] == "Buy groceries"

    # Test get_all_tasks
    all_tasks = tm.get_all_tasks()
    assert len(all_tasks) == 2
    assert all_tasks[0]["id"] == 1
    assert all_tasks[1]["id"] == 2

    # Test update_task
    result = tm.update_task(1, "Buy groceries and milk")
    assert result == True
    updated_task = tm.get_task(1)
    assert updated_task["title"] == "Buy groceries and milk"

    # Test update with invalid ID
    result = tm.update_task(99, "Invalid")
    assert result == False

    # Test mark_complete
    result = tm.mark_complete(1)
    assert result == True
    task = tm.get_task(1)
    assert task["status"] == STATUS_COMPLETE

    # Test mark_incomplete
    result = tm.mark_incomplete(1)
    assert result == True
    task = tm.get_task(1)
    assert task["status"] == STATUS_INCOMPLETE

    # Test delete_task
    result = tm.delete_task(2)
    assert result == True
    assert tm.task_exists(2) == False
    all_tasks = tm.get_all_tasks()
    assert len(all_tasks) == 1

    # Test ID not reused
    task3 = tm.add_task("New task")
    assert task3["id"] == 3  # Should be 3, not 2

    print("[PASS] TaskManager tests passed")


def test_edge_cases():
    """Test edge cases."""
    print("\nTesting edge cases...")

    tm = TaskManager()

    # Test empty title
    try:
        tm.add_task("")
        assert False, "Should raise ValueError"
    except ValueError:
        pass

    # Test whitespace title
    try:
        tm.add_task("   ")
        assert False, "Should raise ValueError"
    except ValueError:
        pass

    # Test very long title
    try:
        tm.add_task("A" * 201)
        assert False, "Should raise ValueError"
    except ValueError:
        pass

    # Test operations on empty list
    assert tm.delete_task(1) == False
    assert tm.update_task(1, "test") == False
    assert tm.mark_complete(1) == False

    print("[PASS] Edge case tests passed")


def main():
    """Run all tests."""
    print("=" * 60)
    print("Running Basic Functionality Tests")
    print("=" * 60)

    try:
        test_task_model()
        test_task_manager()
        test_edge_cases()

        print("\n" + "=" * 60)
        print("[SUCCESS] ALL TESTS PASSED")
        print("=" * 60)
        print("\nThe application is ready to use!")
        print("Run: python src/todo_app.py")
        return 0
    except AssertionError as e:
        print(f"\n[FAIL] TEST FAILED: {e}")
        return 1
    except Exception as e:
        print(f"\n[ERROR] UNEXPECTED ERROR: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
