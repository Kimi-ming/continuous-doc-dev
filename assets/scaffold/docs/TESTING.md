# Testing

Define how to verify work before marking tasks complete.

## Current Verification

No application stack has been chosen yet.

Documentation-only changes can be checked with:

```sh
rg --files
git diff --check
```

Document loop readiness can be checked with:

```sh
python3 skills/continuous-doc-dev/scripts/audit_docs.py .
python3 skills/continuous-doc-dev/scripts/next_task.py .
python3 skills/continuous-doc-dev/scripts/check_docs.py .
```

## Required Before First Code Task Is Done

Add at least one repeatable verification path:

- Build command, test command, smoke script, or manual verification checklist.
- Expected output or success condition.
- Required environment setup.

## Verification Log Template

````md
## YYYY-MM-DD

Command:

```sh
example command
```

Result: passed, failed, or not run.

Notes:

- ...
````
