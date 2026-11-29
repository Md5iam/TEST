def add_task(tasks: list[str], task: str) -> list[str]:
    """Append a task to the to-do list and return the updated list."""
    tasks.append(task)
    return tasks


def done(tasks: list[str], index: int) -> list[str]:
    """Mark the task at the given index as done and return the updated list."""
    if isinstance(index, bool) or not isinstance(index, int):
        raise TypeError("Task index must be an integer.")
    if index < 0 or index >= len(tasks):
        raise IndexError("Task index out of range.")
    if not tasks[index].startswith("[x] "):
        tasks[index] = f"[x] {tasks[index]}"
    return tasks

