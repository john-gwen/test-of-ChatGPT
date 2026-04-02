# Task Tracker

A small command-line task tracker built in Python.

This project shows how a quick prototype can be turned into a clean, GitHub-style repository with:

- clear project structure
- reusable application logic
- JSON-based persistence
- unit tests
- an installable package layout

## Features

- Add tasks
- List tasks
- Mark tasks complete
- Save tasks to a local JSON file
- Run from the command line

## Project Structure

```text
task-tracker-github-style/
├── README.md
├── pyproject.toml
├── .gitignore
├── task_tracker/
│   ├── __init__.py
│   ├── cli.py
│   └── manager.py
└── tests/
    └── test_manager.py
```

## Requirements

- Python 3.10+

## Quick Start

Clone the repo, then from the project root:

```bash
python -m task_tracker.cli
```

## Example Usage

```text
Command (add/list/done/quit): add
Task: Finish QBR outline
Task added.

Command (add/list/done/quit): list
0: [ ] Finish QBR outline

Command (add/list/done/quit): done
Task number: 0
Task marked complete.
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Design Notes

The repository separates:

- **CLI behavior** in `task_tracker/cli.py`
- **business logic and persistence** in `task_tracker/manager.py`
- **tests** in `tests/test_manager.py`

That keeps the code easier to extend later with features like delete, due dates, priorities, or a web UI.

## Future Improvements

- Delete tasks
- Edit tasks
- Due dates and priorities
- Rich terminal UI
- Packaging and publishing
- CI workflow for tests

## License

MIT
