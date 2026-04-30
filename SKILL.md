---
name: continuous-doc-dev
description: Actively and continuously drive development from project documents. Use when Codex should scaffold, audit, choose the next task, implement, verify, reconcile, loop across multiple tasks, or maintain a document-driven development loop; resume work from ROADMAP/TASKS/SPEC/ARCHITECTURE/TESTING/DECISIONS/HANDOFF/README/RUNBOOK/API docs; update different document types while coding; or when the user mentions continuous development, autonomous document-based development, uninterrupted development, docs as source of truth, task queues, acceptance criteria, "按照文档主动开发", "按照文档连续开发", "连续不断开发", or "文档驱动开发".
---

# Continuous Doc Dev

## Overview

Use this skill to make the repository itself carry the project memory and drive
the next development action. Treat documents as a task state machine: specs
define correctness, tasks select work, testing proves completion, architecture
constrains implementation, handoff captures current state, and decisions
preserve durable context.

## Quick Triage

Before editing, run an audit when the repository has unknown or mixed docs:

```sh
python3 skills/continuous-doc-dev/scripts/audit_docs.py .
```

If the skill is installed globally rather than checked into the repo, use the
global script path:

```sh
python3 /Users/kimi/.codex/skills/continuous-doc-dev/scripts/audit_docs.py .
```

Use the audit output to choose a mode, missing docs to create, and the next
task candidate.

To actively choose the next development step, run:

```sh
python3 skills/continuous-doc-dev/scripts/next_task.py .
```

To check whether the docs still form a coherent development loop, run:

```sh
python3 skills/continuous-doc-dev/scripts/check_docs.py .
```

## Modes

Choose the mode from the user's request and repository state.

- **Scaffold**: Create a document-driven loop in a new or under-documented repo.
- **Resume**: Read existing docs, pick the next unblocked task, implement it,
  verify it, and update docs.
- **Reconcile**: Fix stale or conflicting docs after code changed.
- **Convert**: Turn an existing plan, README, issue list, or design note into
  a continuous development system.
- **Handoff**: Refresh the compact current-state summary after a long session,
  milestone, or context-heavy change.
- **Active Develop**: Let the docs select the next safe task, implement it,
  verify it, and close the loop without waiting for another instruction.
- **Continuous Develop**: Repeat Active Develop across ready tasks until a stop
  condition is reached.

For a new scaffold, prefer running:

```sh
python3 skills/continuous-doc-dev/scripts/create_scaffold.py .
```

Use `--skip-existing` for existing repositories. Use `--force` only when the
user explicitly wants to replace existing scaffold files. The script copies
templates from `assets/scaffold/`.

## Startup Workflow

1. Inventory project files with `rg --files`.
2. Run `audit_docs.py` when the document set is unfamiliar.
3. Run `next_task.py` when the user wants Codex to proceed from docs.
4. Identify available document types:
   - Product/spec docs: `SPEC.md`, `PRD.md`, `requirements.md`
   - Task docs: `TASKS.md`, `TODO.md`, issue lists
   - Planning docs: `ROADMAP.md`, milestones
   - Architecture docs: `ARCHITECTURE.md`, design docs, ADRs
   - Verification docs: `TESTING.md`, CI docs, runbooks
   - Memory docs: `DECISIONS.md`, `HANDOFF.md`, changelogs, release notes
   - Onboarding docs: `README.md`, setup guides
5. Read only the docs needed for the current mode.
6. If document responsibilities are unclear, read
   `references/document-types.md`.
7. Execute the smallest useful change and keep docs synchronized.

## Active Development Loop

When the user asks Codex to actively develop from docs:

1. Run `next_task.py .`.
2. Read the recommended docs and the selected task block.
3. If the selected task is clear, implement it without asking for another
   confirmation.
4. If the selected task requires product direction that is not in the docs, ask
   one focused question or write down a conservative assumption before editing.
5. Run the task's verification or the closest verification listed in
   `docs/TESTING.md`.
6. Run `check_docs.py .` after updating docs.
7. Refresh `docs/HANDOFF.md` with the completed work, verification status,
   blockers, and next recommended task.

Do not start a task that `next_task.py` reports as blocked. Split vague work
into smaller tasks before implementing.

## Continuous Development Loop

When the user asks for continuous or uninterrupted development:

1. Run the Active Development Loop for the selected task.
2. After verification and doc updates, run `next_task.py .` again.
3. Continue with the next ready task without asking for confirmation.
4. Repeat until a stop condition occurs.
5. Update `docs/HANDOFF.md` after each completed task so a new session can
   continue the loop.

Stop only when:

- No ready task remains.
- The next task is blocked.
- Verification fails and the failure is not obviously caused by the current
  change.
- A missing requirement would change product direction.
- The task needs external credentials, network access, or user approval.
- The user asks to pause or stop.

For long-running work, keep each cycle small: one task, one verification pass,
one doc sync. This keeps the loop recoverable even if the session is interrupted.

## Resume Loop

When asked to continue development from docs:

1. Read task, spec, architecture, testing, and decision docs.
2. Select the first unchecked task that is unblocked and has acceptance
   criteria.
3. If the next task is too broad, split it in the task doc before coding.
4. Implement the smallest verifiable change.
5. Run the relevant verification from the testing doc.
6. Update each affected document type:
   - Task doc: mark done, blocked, or split.
   - Spec doc: reflect behavior that now defines correctness.
   - Testing doc: add or adjust verification commands.
   - Architecture doc: update boundaries only if they changed.
   - Decision doc: record durable tradeoffs.
   - Handoff doc: refresh current task, state, verification, and next step.
   - README/setup docs: update only when user-facing setup or usage changed.

Do not mark a task complete when verification was not run. Instead, leave the
task open or note the verification gap clearly.

## Document-Specific Development

Use these default responsibilities:

- **Spec/PRD**: Source of truth for user goals, workflows, acceptance criteria,
  non-goals, and open questions.
- **Tasks/TODO**: Source of truth for execution order, blockers, and completion
  status.
- **Roadmap**: Phase-level intent, not detailed implementation steps.
- **Architecture/design**: Boundaries, constraints, stack choices, and module
  contracts.
- **Decisions/ADR**: Durable choices with context and consequences.
- **Handoff/current state**: Compact session-to-session state: active goal,
  last completed work, verification status, blockers, and next task.
- **Testing/QA**: Commands, manual scenarios, expected results, and known gaps.
- **README/setup**: Fast path for humans to install, run, and understand the
  project.
- **Runbook/ops**: Operational procedures, recovery steps, releases, and
  environment-specific knowledge.
- **API/reference**: Stable contracts and factual details; avoid roadmap prose.

For more detailed handling rules, use `references/document-types.md`.

## Update Matrix

Use this matrix after every implementation change:

| Change discovered | Update |
| --- | --- |
| User-visible behavior changed | Spec and task docs |
| Setup, run, or command changed | README/setup and testing docs |
| Boundary, dependency, or data flow changed | Architecture docs |
| Tradeoff will matter later | Decisions/ADR |
| Verification added or skipped | Testing docs |
| Follow-up found | Task doc |
| Session state changed | Handoff doc |

## Conflict Rules

- If docs disagree, prefer the most specific and most recently maintained doc,
  then record the reconciliation.
- If code and docs disagree, inspect the implementation and update the docs or
  create a task to fix the implementation.
- If a requirement is missing but the next implementation step is obvious,
  document the assumption before coding.
- If a missing requirement changes product direction, ask the user instead of
  guessing.

## Completion Checklist

Before finishing a session:

- Verify the selected task or state why verification could not run.
- Run `check_docs.py .` when the repository has the skill scripts available.
- Update changed document types according to their responsibilities.
- Refresh `docs/HANDOFF.md` when it exists or when the next session would need
  context that is not obvious from `docs/TASKS.md`.
- Add follow-up tasks for unfinished work.
- Leave a concise final summary: completed, verified, docs updated, next task.
