#!/usr/bin/env python3
"""Check whether project docs form a coherent development loop."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from audit_docs import CORE_DOCS, has_placeholder
from next_task import parse_tasks, task_files


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", default=".", help="Repository root.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return a non-zero exit code for warnings as well as errors.",
    )
    return parser.parse_args()


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", text.lower())


def handoff_mentions_open_task(root: Path, open_titles: list[str]) -> bool:
    handoff = root / "docs/HANDOFF.md"
    if not handoff.exists() or not open_titles:
        return True
    try:
        text = normalize(handoff.read_text(encoding="utf-8"))
    except UnicodeDecodeError:
        return False
    return any(normalize(title) in text for title in open_titles[:3])


def testing_has_commands(root: Path) -> bool:
    testing = root / "docs/TESTING.md"
    if not testing.exists():
        return False
    try:
        text = testing.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return False
    return "```sh" in text or "```bash" in text


def main() -> int:
    args = parse_args()
    root = Path(args.target).resolve()
    errors: list[str] = []
    warnings: list[str] = []

    for relative in CORE_DOCS:
        if not (root / relative).exists():
            errors.append(f"Missing recommended doc: {relative}")

    tasks = [task for file in task_files(root) for task in parse_tasks(file, root)]
    open_tasks = [task for task in tasks if not task.done]
    ready_tasks = [task for task in open_tasks if not task.blocked]

    if not tasks:
        errors.append("No markdown checkbox tasks found.")
    elif not ready_tasks and open_tasks:
        warnings.append("All remaining tasks appear blocked.")
    elif not open_tasks:
        warnings.append("No open tasks remain; add the next task or refresh handoff.")

    if ready_tasks:
        first = ready_tasks[0]
        if not first.has_acceptance:
            warnings.append(
                f"Next task lacks acceptance criteria: {first.file}:{first.line}"
            )
        if not first.has_verification:
            warnings.append(
                f"Next task lacks task-specific verification: {first.file}:{first.line}"
            )

    if not testing_has_commands(root):
        warnings.append("docs/TESTING.md has no shell command block.")

    if not handoff_mentions_open_task(root, [task.title for task in ready_tasks]):
        warnings.append("docs/HANDOFF.md does not mention the next ready task.")

    docs_to_scan = [
        "docs/SPEC.md",
        "docs/ARCHITECTURE.md",
        "docs/TESTING.md",
        "docs/HANDOFF.md",
    ]
    for relative in docs_to_scan:
        path = root / relative
        if path.exists() and has_placeholder(path):
            warnings.append(f"Placeholder remains in {relative}")

    print(f"Repository: {root}")
    if errors:
        print("\nErrors:")
        for item in errors:
            print(f"- {item}")
    if warnings:
        print("\nWarnings:")
        for item in warnings:
            print(f"- {item}")
    if not errors and not warnings:
        print("\nDocument loop: OK")
    elif not errors:
        print("\nDocument loop: OK with warnings")
    else:
        print("\nDocument loop: failed")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
