#!/usr/bin/env python3
"""Copy the continuous-doc-dev scaffold into a repository."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Repository root to receive the scaffold.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing scaffold files.",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Write missing scaffold files and leave existing files unchanged.",
    )
    parser.add_argument(
        "--only",
        action="append",
        default=[],
        metavar="PATH",
        help="Only copy this scaffold path. May be repeated.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned file writes without changing files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.force and args.skip_existing:
        raise SystemExit("--force and --skip-existing cannot be used together.")

    skill_root = Path(__file__).resolve().parents[1]
    scaffold_root = skill_root / "assets" / "scaffold"
    target_root = Path(args.target).resolve()

    if not scaffold_root.exists():
        raise SystemExit(f"Missing scaffold templates: {scaffold_root}")

    only_paths = {Path(item) for item in args.only}
    writes: list[tuple[Path, Path, str]] = []
    conflicts: list[Path] = []

    for source in sorted(scaffold_root.rglob("*")):
        if source.is_dir():
            continue
        relative = source.relative_to(scaffold_root)
        if only_paths and relative not in only_paths:
            continue
        destination = target_root / relative
        if destination.exists() and args.skip_existing:
            writes.append((source, destination, "skip"))
            continue
        writes.append((source, destination, "write"))
        if destination.exists() and not args.force:
            conflicts.append(destination)

    if conflicts:
        print("Refusing to overwrite existing files:")
        for path in conflicts:
            print(f"- {path}")
        print("Re-run with --force to overwrite them.")
        return 2

    for source, destination, action in writes:
        if action == "skip":
            print(f"Skipping existing {destination}")
            continue
        print(f"{'Would write' if args.dry_run else 'Writing'} {destination}")
        if args.dry_run:
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
