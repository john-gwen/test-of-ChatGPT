from __future__ import annotations

from task_tracker.manager import TaskManager


def print_tasks(manager: TaskManager) -> None:
    tasks = manager.list_tasks()
    if not tasks:
        print("No tasks yet.")
        return

    for i, task in enumerate(tasks):
        status = "✓" if task["completed"] else " "
        print(f"{i}: [{status}] {task['description']}")


def main() -> None:
    manager = TaskManager()

    while True:
        command = input("Command (add/list/done/quit): ").strip().lower()

        if command == "add":
            description = input("Task: ")
            try:
                manager.add_task(description)
                print("Task added.")
            except ValueError as exc:
                print(exc)

        elif command == "list":
            print_tasks(manager)

        elif command == "done":
            try:
                index = int(input("Task number: "))
                manager.complete_task(index)
                print("Task marked complete.")
            except ValueError as exc:
                print(exc)

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
