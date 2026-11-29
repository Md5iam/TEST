import unittest

from src.todo import add_task, done


class TestTodo(unittest.TestCase):
    """Tests for the to-do list helper functions."""

    def test_add_task_appends_to_list(self) -> None:
        """Verify add_task appends a new task and returns the list."""
        tasks: list[str] = ["buy milk"]
        result = add_task(tasks, "walk dog")
        self.assertEqual(result, ["buy milk", "walk dog"])
        self.assertIs(result, tasks)

    def test_done_marks_task_as_completed(self) -> None:
        """Verify done prefixes the selected task with '[x] '."""
        tasks: list[str] = ["buy milk", "walk dog"]
        result = done(tasks, 1)
        self.assertEqual(result, ["buy milk", "[x] walk dog"])
        self.assertIs(result, tasks)

    def test_done_already_completed_task(self) -> None:
        """Verify done leaves an already-completed task unchanged."""
        tasks: list[str] = ["[x] buy milk"]
        result = done(tasks, 0)
        self.assertEqual(result, ["[x] buy milk"])

    def test_done_negative_index_raises_error(self) -> None:
        """Verify done raises IndexError for a negative index."""
        tasks: list[str] = ["buy milk"]
        with self.assertRaises(IndexError):
            done(tasks, -1)

    def test_done_out_of_range_or_empty_list_raises_error(self) -> None:
        """Verify done raises IndexError when index is out of bounds or list is empty."""
        with self.assertRaises(IndexError):
            done(["buy milk"], 1)
        with self.assertRaises(IndexError):
            done([], 0)

    def test_done_invalid_index_type_raises_error(self) -> None:
        """Verify done raises TypeError for non-integer or boolean indexes."""
        with self.assertRaises(TypeError):
            done(["buy milk"], "0")  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            done(["buy milk"], True)


if __name__ == "__main__":
    unittest.main()
