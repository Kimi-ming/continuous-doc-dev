# Document Type Strategy

Use this reference when deciding how each document should guide or absorb
continuous development work.

## Product Specification

Common names: `SPEC.md`, `PRD.md`, `requirements.md`, `product.md`.

Purpose:

- Define the product goal.
- Define users and primary workflows.
- Define acceptance criteria and non-goals.
- Hold open questions that affect correctness.

Update when:

- Behavior changes.
- A task reveals missing acceptance criteria.
- A product decision changes what "done" means.

Avoid:

- Detailed implementation steps.
- Long task queues.
- Release notes.

## Task Queue

Common names: `TASKS.md`, `TODO.md`, issue lists, project boards.

Purpose:

- Choose the next unit of work.
- Track blockers.
- Split broad work into verifiable tasks.
- Preserve follow-ups discovered during implementation.

Good task shape:

```md
- [ ] Implement feature name.
  - Acceptance criteria:
    - ...
  - Verification:
    - ...
  - Blocked by:
    - ...
```

Update when:

- A task is completed.
- A task is blocked.
- A task is too large and needs splitting.
- Implementation reveals a follow-up.

Avoid:

- Product philosophy.
- Architecture prose.
- Detailed logs of every command.

## Roadmap

Common names: `ROADMAP.md`, milestones, phase plan.

Purpose:

- Track phase-level direction.
- Keep near-term work connected to a larger goal.
- Say what is active, planned, or deferred.

Update when:

- A phase starts or ends.
- A milestone changes.
- Priorities change.

Avoid:

- Day-to-day implementation details.
- Overly granular task checklists.

## Architecture And Design

Common names: `ARCHITECTURE.md`, `DESIGN.md`, `system-design.md`.

Purpose:

- Record stack choices.
- Define module boundaries.
- Explain data flow and integration boundaries.
- Capture constraints that future changes must respect.

Update when:

- A new subsystem or boundary appears.
- A dependency or storage choice changes.
- A task exposes an architecture constraint.

Avoid:

- Repeating code comments.
- Capturing temporary experiments as permanent design.

## Decisions And ADRs

Common names: `DECISIONS.md`, `ADR/`, `docs/decisions/`.

Purpose:

- Preserve durable choices.
- Explain context, tradeoffs, and consequences.
- Make future reversals intentional.

Add a decision when:

- The team chooses between meaningful alternatives.
- A dependency, protocol, database, framework, or architecture pattern is chosen.
- A workaround becomes part of the expected design.

Avoid:

- Logging every small implementation detail.
- Recording decisions without consequences.

## Handoff And Current State

Common names: `HANDOFF.md`, `CURRENT_STATE.md`, `STATUS.md`.

Purpose:

- Give the next agent or developer a short state snapshot.
- Point to the active goal and current task.
- Capture verification status, blockers, and the next recommended action.

Update when:

- A session completes.
- Work is paused with unresolved context.
- The next task depends on state that is spread across several docs.
- A milestone or phase changes.

Avoid:

- Becoming a second task queue.
- Copying full specs, decisions, or test logs.
- Replacing durable docs; link to them instead.

## Testing And QA

Common names: `TESTING.md`, `QA.md`, CI docs.

Purpose:

- Define commands and manual flows that prove work.
- Capture expected results.
- Record known gaps and environment requirements.

Update when:

- A new build, lint, test, or smoke command is added.
- A manual verification flow changes.
- A task cannot be fully verified and the gap matters later.

Avoid:

- Vague statements like "run tests" without command or expected result.
- Mixing unreproducible session logs into the main instructions.

## README And Onboarding

Common names: `README.md`, `CONTRIBUTING.md`, setup guides.

Purpose:

- Help a human understand, install, run, and contribute quickly.
- Link to deeper docs instead of duplicating them.

Update when:

- Setup, run, or test commands change.
- The project purpose changes.
- A new contributor would otherwise get stuck.

Avoid:

- Full internal design history.
- Long roadmaps that belong in planning docs.

## Runbooks And Operations

Common names: `RUNBOOK.md`, `OPERATIONS.md`, deployment docs.

Purpose:

- Document operational procedures.
- Explain how to deploy, recover, monitor, rotate secrets, or debug incidents.

Update when:

- Deployment or release steps change.
- A new operational failure mode is discovered.
- A recovery procedure is tested.

Avoid:

- Product requirements.
- Local-only development notes unless they affect operations.

## API And Reference Docs

Common names: `API.md`, `REFERENCE.md`, generated reference docs.

Purpose:

- Describe stable contracts.
- Keep factual details easy to scan.
- Separate reference facts from tutorials and planning.

Update when:

- Public interfaces change.
- Parameters, schemas, status codes, events, or config keys change.

Avoid:

- Narrative roadmap text.
- Unverified examples.
