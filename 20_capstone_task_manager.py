"""Level 3 capstone: a CLI task manager combining OOP, typing, JSON
persistence, decorators, argparse, logging and generators.

Usage:
    python 20_capstone_task_manager.py add "Write report" --priority 2
    python 20_capstone_task_manager.py list
    python 20_capstone_task_manager.py done 1
    python 20_capstone_task_manager.py stats
"""
from __future__ import annotations

import argparse
import functools
import json
import logging
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterator

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger("tasks")
DB = Path(__file__).with_name(".tasks.json")


@dataclass
class Task:
    id: int
    title: str
    priority: int = 3
    done: bool = False
    created: str = ""

    def __post_init__(self):
        self.created = self.created or datetime.now().isoformat(timespec="seconds")


def logged(func):
    @functools.wraps(func)
    def wrapper(*a, **kw):
        log.info("running %s", func.__name__)
        return func(*a, **kw)
    return wrapper


class TaskManager:
    def __init__(self, path: Path = DB):
        self.path = path
        self.tasks: list[Task] = self._load()

    def _load(self) -> list[Task]:
        if not self.path.exists():
            return []
        return [Task(**t) for t in json.loads(self.path.read_text())]

    def _save(self) -> None:
        self.path.write_text(json.dumps([asdict(t) for t in self.tasks], indent=2))

    @logged
    def add(self, title: str, priority: int = 3) -> Task:
        task = Task(id=max((t.id for t in self.tasks), default=0) + 1, title=title, priority=priority)
        self.tasks.append(task)
        self._save()
        return task

    def complete(self, task_id: int) -> Task:
        for t in self.tasks:
            if t.id == task_id:
                t.done = True
                self._save()
                return t
        raise KeyError(f"No task with id {task_id}")

    def pending(self) -> Iterator[Task]:
        yield from sorted((t for t in self.tasks if not t.done), key=lambda t: t.priority)

    def stats(self) -> dict[str, int]:
        done = sum(t.done for t in self.tasks)
        return {"total": len(self.tasks), "done": done, "pending": len(self.tasks) - done}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Tiny task manager")
    sub = p.add_subparsers(dest="cmd", required=True)
    add = sub.add_parser("add"); add.add_argument("title"); add.add_argument("--priority", type=int, default=3)
    sub.add_parser("list")
    done = sub.add_parser("done"); done.add_argument("id", type=int)
    sub.add_parser("stats")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    mgr = TaskManager()
    try:
        if args.cmd == "add":
            print("Added:", mgr.add(args.title, args.priority))
        elif args.cmd == "list":
            for t in mgr.pending():
                print(f"[{t.id}] (p{t.priority}) {t.title}")
        elif args.cmd == "done":
            print("Completed:", mgr.complete(args.id).title)
        elif args.cmd == "stats":
            print(mgr.stats())
    except KeyError as exc:
        log.error(exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
