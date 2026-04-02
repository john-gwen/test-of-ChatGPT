from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class TaskManager:
    """Manage tasks and persist them to a JSON file."""

    def __init__(self, data_file: str | Path = "tasks.json") -> None:
        self.data_file = Path(data_file)
        self.tasks: list[dict[str, Any]] = self._load_tasks()

    def _load_tasks(self) -> list[dict[str, Any]]:
        if not self.data_file.exists():
            return []

        try:
            raw = json.loads(self.data_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []

        if not isinstance(raw, list):
            return []

        return raw

    def _save_tasks(self) -> None:
        self.data_file.write_text(
            json.dumps(self.tasks, indent=2),
            encoding="utf-8",
        )

    def add_task(self, description: str) -> None:
        description = description.strip()
        if not description:
            raise ValueError("Task description cannot be empty.")

        self.tasks.append(
            {
                "description": description,
                "completed": False,
            }
        )
        self._save_tasks()

    def list_tasks(self) -> list[dict[str, Any]]:
        return self.tasks

    def complete_task(self, index: int) -> None:
        if index < 0 or index >= len(self.tasks):
            raise ValueError("Invalid task index.")

        self.tasks[index]["completed"] = True
        self._save_tasks()
