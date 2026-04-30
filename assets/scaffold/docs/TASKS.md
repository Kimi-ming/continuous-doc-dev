# Tasks

This is the source of truth for Codex task selection.

## Current Queue

- [ ] Define the product goal.
  - Acceptance criteria:
    - `docs/SPEC.md` states the primary user.
    - `docs/SPEC.md` states the primary workflow.
    - `docs/SPEC.md` lists non-goals.
    - `docs/HANDOFF.md` points to the next recommended task.

- [ ] Choose the implementation stack.
  - Acceptance criteria:
    - `docs/ARCHITECTURE.md` lists language, framework, runtime, and storage
      choices.
    - Tradeoffs are recorded in `docs/DECISIONS.md`.
    - Run or test commands are added to `docs/TESTING.md`.
  - Blocked by:
    - Product goal is not defined.

- [ ] Add the first runnable project skeleton.
  - Acceptance criteria:
    - The repository has a minimal entry point.
    - There is a local run command.
    - There is at least one smoke check.
  - Blocked by:
    - Implementation stack is not chosen.

## Backlog

- [ ] Add CI after local verification is stable.
- [ ] Add contributor setup docs after the stack is chosen.

## Done

- [ ] Create document-driven development scaffold.
