# Codex Development Guide

This repository is designed for document-driven continuous development. Before
changing code, recover the current project state from `docs/`.

## Operating Loop

1. Run `python3 skills/continuous-doc-dev/scripts/next_task.py .` when the
   skill exists in the repository.
2. Read the recommended docs and selected task.
3. Confirm acceptance criteria and constraints before editing.
4. Implement the smallest useful change that can be verified.
5. Run the relevant verification commands from `docs/TESTING.md`.
6. Run `python3 skills/continuous-doc-dev/scripts/check_docs.py .`.
7. Update affected docs before finishing.

## Continuous Mode

When asked to develop continuously, repeat the operating loop after each
completed task. Stop only when no ready task remains, the next task is blocked,
verification fails, a missing requirement changes product direction, an external
approval is needed, or the user asks to pause.

## Source Of Truth

- `docs/TASKS.md`: execution order and task status.
- `docs/SPEC.md`: product correctness and acceptance criteria.
- `docs/ARCHITECTURE.md`: stack, boundaries, and constraints.
- `docs/TESTING.md`: verification commands and manual checks.
- `docs/DECISIONS.md`: durable technical decisions.
- `docs/ROADMAP.md`: phase-level direction.
- `docs/HANDOFF.md`: compact current-state handoff.

## Completion Rules

- Do not mark a task done until verification has run or the gap is documented.
- Split broad tasks before implementing them.
- Record important tradeoffs in `docs/DECISIONS.md`.
- Refresh `docs/HANDOFF.md` when session state changes.
- Keep changes scoped to the selected task.
