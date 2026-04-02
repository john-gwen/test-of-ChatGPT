from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from task_tracker.manager import TaskManager


class TaskManagerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "tasks.json"
        self.manager = TaskManager(self.data_file)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_add_task(self) -> None:
        self.manager.add_task("Write README")
        self.assertEqual(len(self.manager.list_tasks()), 1)
        self.assertEqual(self.manager.list_tasks()[0]["description"], "Write README")
        self.assertFalse(self.manager.list_tasks()[0]["completed"])

    def test_add_empty_task_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_complete_task(self) -> None:
        self.manager.add_task("Ship v1")
        self.manager.complete_task(0)
        self.assertTrue(self.manager.list_tasks()[0]["completed"])

    def test_complete_invalid_index_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.manager.complete_task(99)

    def test_tasks_persist_to_disk(self) -> None:
        self.manager.add_task("Persistent task")
        second_manager = TaskManager(self.data_file)
        self.assertEqual(second_manager.list_tasks()[0]["description"], "Persistent task")


if __name__ == "__main__":
    unittest.main()
