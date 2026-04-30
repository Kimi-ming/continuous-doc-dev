#!/usr/bin/env python3
"""Audit a repository for document-driven continuous development readiness."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


CORE_DOCS = [
    "AGENTS.md",
    "docs/ROADMAP.md",
    "docs/TASKS.md",
    "docs/SPEC.md",
    "docs/ARCHITECTURE.md",
    "docs/TESTING.md",
    "docs/DECISIONS.md",
    "docs/HANDOFF.md",
]

DOC_PATTERNS = {
    "spec": re.compile(r"(^|[/_.-])(spec|prd|requirements?|product|需求|规格|产品)([/_.-]|$)", re.I),
    "tasks": re.compile(r"(^|[/_.-])(tasks?|todo|backlog|任务|待办)([/_.-]|$)", re.I),
    "roadmap": re.compile(r"(^|[/_.-])(roadmap|milestones?|路线图|里程碑)([/_.-]|$)", re.I),
    "architecture": re.compile(r"(^|[/_.-])(architecture|design|adr|架构|设计)([/_.-]|$)", re.I),
    "testing": re.compile(r"(^|[/_.-])(testing|qa|ci|测试|验证)([/_.-]|$)", re.I),
    "decisions": re.compile(r"(^|[/_.-])(decisions?|adr|决策)([/_.-]|$)", re.I),
    "handoff": re.compile(r"(^|[/_.-])(handoff|current_state|status|交接|状态)([/_.-]|$)", re.I),
    "readme": re.compile(r"(^|[/_.-])readme([/_.-]|$)", re.I),
    "runbook": re.compile(r"(^|[/_.-])(runbook|operations|deploy|运维|部署)([/_.-]|$)", re.I),
    "api": re.compile(r"(^|[/_.-])(api|reference|接口|参考)([/_.-]|$)", re.I),
}

CHECKBOX_RE = re.compile(r"^\s*[-*]\s+\[(?P<mark>[ xX])\]\s+(?P<title>.+?)\s*$")


@dataclass
class TaskStats:
    total: int = 0
    done: int = 0
    first_open: str | None = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", default=".", help="Repository root.")
    parser.add_argument(
        "--include-skills",
        action="store_true",
        help="Include skill package files when auditing docs.",
    )
    return parser.parse_args()


def iter_docs(root: Path, include_skills: bool) -> list[Path]:
    ignored = {".git", "node_modules", ".venv", "dist", "build"}
    if not include_skills:
        ignored.add("skills")
    docs: list[Path] = []
    for path in root.rglob("*"):
        if any(part in ignored for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in {".md", ".mdx", ".txt"}:
            docs.append(path)
    return sorted(docs)


def classify(path: Path) -> set[str]:
    text = str(path.with_suffix("")).replace("\\", "/")
    return {name for name, pattern in DOC_PATTERNS.items() if pattern.search(text)}


def parse_task_stats(path: Path) -> TaskStats:
    stats = TaskStats()
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return stats

    for line in lines:
        match = CHECKBOX_RE.match(line)
        if not match:
            continue
        stats.total += 1
        mark = match.group("mark")
        if mark.lower() == "x":
            stats.done += 1
        elif stats.first_open is None:
            stats.first_open = match.group("title").strip()
    return stats


def has_placeholder(path: Path) -> bool:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return False
    needles = ["To be defined", "TODO", "TBD", "待定义"]
    return any(needle in text for needle in needles)


def main() -> int:
    args = parse_args()
    root = Path(args.target).resolve()
    docs = iter_docs(root, include_skills=args.include_skills)
    existing = {str(path.relative_to(root)) for path in docs}

    print(f"Repository: {root}")
    print(f"Markdown-like docs: {len(docs)}")

    missing = [doc for doc in CORE_DOCS if doc not in existing]
    if missing:
        print("\nMissing recommended docs:")
        for doc in missing:
            print(f"- {doc}")
    else:
        print("\nCore docs: complete")

    by_type: dict[str, list[str]] = {name: [] for name in DOC_PATTERNS}
    for path in docs:
        relative = str(path.relative_to(root))
        for doc_type in classify(path.relative_to(root)):
            by_type[doc_type].append(relative)

    print("\nDetected document types:")
    for doc_type, paths in by_type.items():
        if paths:
            print(f"- {doc_type}: {', '.join(paths[:5])}")

    task_candidates = by_type["tasks"]
    task_stats = TaskStats()
    for relative in task_candidates:
        current = parse_task_stats(root / relative)
        task_stats.total += current.total
        task_stats.done += current.done
        if task_stats.first_open is None and current.first_open:
            task_stats.first_open = current.first_open

    if task_stats.total:
        print("\nTask status:")
        print(f"- total: {task_stats.total}")
        print(f"- done: {task_stats.done}")
        print(f"- open: {task_stats.total - task_stats.done}")
        if task_stats.first_open:
            print(f"- first open task: {task_stats.first_open}")

    placeholders = [
        str(path.relative_to(root)) for path in docs if has_placeholder(path)
    ]
    if placeholders:
        print("\nDocs with placeholders:")
        for relative in placeholders[:10]:
            print(f"- {relative}")

    print("\nSuggested mode:")
    if len(docs) <= 2 or len(missing) >= 5:
        print("- Scaffold")
        print("- Run create_scaffold.py with --skip-existing for existing files.")
    elif task_stats.first_open:
        print("- Resume")
        print(f"- Start from task: {task_stats.first_open}")
    elif placeholders:
        print("- Reconcile")
        print("- Replace placeholders with project-specific decisions.")
    else:
        print("- Handoff")
        print("- Refresh current state and add the next task if needed.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
