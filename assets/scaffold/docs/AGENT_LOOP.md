# Continuous Codex Loop

Use this loop when continuing development from repository documents.

## Start

Run the task selector when available:

```sh
python3 skills/continuous-doc-dev/scripts/next_task.py .
```

Then read these files in order:

1. `docs/ROADMAP.md`
2. `docs/TASKS.md`
3. `docs/SPEC.md`
4. `docs/ARCHITECTURE.md`
5. `docs/TESTING.md`
6. `docs/DECISIONS.md`
7. `docs/HANDOFF.md`

## Pick Work

Choose the first unchecked task that:

- Belongs to the active roadmap phase.
- Has clear acceptance criteria.
- Is not blocked.
- Can be completed and verified in one focused session.

## Develop

1. Identify likely files to change.
2. Implement the smallest verifiable change.
3. Add or update tests when useful.
4. Run relevant checks.
5. Fix failures caused by the change.

## Continue

After closing one task, run the task selector again and continue with the next
ready task. Stop only for blockers, failed verification, missing product
direction, required external approval, or an explicit user pause.

## Close

1. Mark completed or blocked tasks.
2. Add follow-up tasks.
3. Update affected specs, testing docs, architecture notes, and decisions.
4. Refresh `docs/HANDOFF.md`.
5. Run the document loop check when available:

```sh
python3 skills/continuous-doc-dev/scripts/check_docs.py .
```

6. Summarize what changed, what was verified, and what comes next.
