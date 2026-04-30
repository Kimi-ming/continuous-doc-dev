#!/usr/bin/env python3
"""Select the next document-driven development task."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

sys.dont_write_bytecode = True

from audit_docs import classify, iter_docs


CHECKBOX_RE = re.compile(
    r"^(?P<indent>\s*)[-*]\s+\[(?P<mark>[ xX])\]\s+(?P<title>.+?)\s*$"
)


@dataclass
class Task:
    title: str
    file: str
    line: int
    done: bool
    blocked: bool
    has_acceptance: bool
    has_verification: bool
    block: list[str]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", default=".", help="Repository root.")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON.",
    )
    return parser.parse_args()


def task_files(root: Path) -> list[Path]:
    docs = iter_docs(root, include_skills=False)
    return [path for path in docs if "tasks" in classify(path.relative_to(root))]


def parse_tasks(path: Path, root: Path) -> list[Task]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return []

    tasks: list[Task] = []
    starts: list[tuple[int, re.Match[str]]] = []
    for index, line in enumerate(lines):
        match = CHECKBOX_RE.match(line)
        if match:
            starts.append((index, match))

    for position, (index, match) in enumerate(starts):
        next_index = starts[position + 1][0] if position + 1 < len(starts) else len(lines)
        block = lines[index:next_index]
        block_text = "\n".join(block).lower()
        title = match.group("title").strip().rstrip(".")
        done = match.group("mark").lower() == "x"
        blocked = any(
            token in block_text
            for token in ["blocked by:", "blocked:", "blocker:", "阻塞", "依赖"]
        )
        has_acceptance = any(
            token in block_text
            for token in ["acceptance criteria", "acceptance:", "验收"]
        )
        has_verification = any(
            token in block_text
            for token in ["verification:", "verify:", "验证", "测试"]
        )
        tasks.append(
            Task(
                title=title,
                file=str(path.relative_to(root)),
                line=index + 1,
                done=done,
                blocked=blocked,
                has_acceptance=has_acceptance,
                has_verification=has_verification,
                block=block,
            )
        )
    return tasks


def recommended_docs(root: Path, task: Task | None) -> list[str]:
    docs = [
        "docs/HANDOFF.md",
        task.file if task else "docs/TASKS.md",
        "docs/SPEC.md",
        "docs/ARCHITECTURE.md",
        "docs/TESTING.md",
        "docs/DECISIONS.md",
    ]
    return [doc for doc in dict.fromkeys(docs) if (root / doc).exists()]


def verification_commands(root: Path) -> list[str]:
    testing = root / "docs/TESTING.md"
    if not testing.exists():
        return ["Add docs/TESTING.md before marking code tasks done."]

    commands: list[str] = []
    in_shell = False
    try:
        lines = testing.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return ["docs/TESTING.md could not be decoded as UTF-8."]

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```") and ("sh" in stripped or "bash" in stripped):
            in_shell = True
            continue
        if stripped.startswith("```") and in_shell:
            in_shell = False
            continue
        if in_shell and stripped and not stripped.startswith("#"):
            commands.append(stripped)
    return commands[:6]


def choose_mode(root: Path, tasks: list[Task]) -> str:
    if not (root / "docs/TASKS.md").exists():
        return "Scaffold"
    if any(not task.done and not task.blocked for task in tasks):
        return "Active Develop"
    if any(not task.done and task.blocked for task in tasks):
        return "Blocked"
    return "Handoff"


def main() -> int:
    args = parse_args()
    root = Path(args.target).resolve()
    tasks = [task for file in task_files(root) for task in parse_tasks(file, root)]
    selected = next((task for task in tasks if not task.done and not task.blocked), None)
    mode = choose_mode(root, tasks)
    payload = {
        "repository": str(root),
        "mode": mode,
        "task": asdict(selected) if selected else None,
        "recommended_docs": recommended_docs(root, selected),
        "verification_commands": verification_commands(root),
        "notes": [],
    }

    if selected and not selected.has_acceptance:
        payload["notes"].append("Selected task has no explicit acceptance criteria.")
    if selected and not selected.has_verification:
        payload["notes"].append("Selected task has no task-specific verification.")
    if mode == "Blocked":
        payload["notes"].append("All remaining tasks appear blocked.")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(f"Repository: {payload['repository']}")
    print(f"Mode: {mode}")
    if selected:
        print("\nNext task:")
        print(f"- {selected.title}")
        print(f"- file: {selected.file}:{selected.line}")
        print(f"- blocked: {'yes' if selected.blocked else 'no'}")
        print(f"- acceptance criteria: {'yes' if selected.has_acceptance else 'no'}")
        print(f"- task verification: {'yes' if selected.has_verification else 'no'}")
    else:
        print("\nNext task: none")

    print("\nRead next:")
    for doc in payload["recommended_docs"]:
        print(f"- {doc}")

    print("\nVerification candidates:")
    for command in payload["verification_commands"]:
        print(f"- {command}")

    if payload["notes"]:
        print("\nNotes:")
        for note in payload["notes"]:
            print(f"- {note}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
