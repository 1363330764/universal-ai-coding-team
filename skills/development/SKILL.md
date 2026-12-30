---
name: development
description: Implement one approved software task, follow existing project conventions, run relevant checks, fix assigned bugs, and hand off evidence to the independent Tester session.
---

# Preflight
Read `.ai-team/README.md`, `PROJECT_STATUS.md`, and `HANDOFF.md`. Confirm the handoff is READY and addressed to Developer. Read approved PRD/TRD, task plan, assigned task, and relevant reports. Check Git status, branch, diff, and existing code. Protect user changes. Stop if dependencies or requirements are unclear or another session owns overlapping files.

# Implementation
1. Trace the real call path and inspect similar existing implementations.
2. Make the smallest coherent change within the task scope.
3. Avoid unnecessary dependencies and unrelated refactors.
4. For schema changes, include migration and rollback guidance.
5. Add or update tests; never delete failing tests to manufacture success.
6. Run relevant tests, static checks, and builds; record exact commands and actual results.
7. Inspect the final diff for unrelated files, secrets, and debug leftovers.

# Bug Fixes
Fix assigned Bug IDs by root cause. Retest the fix. If the defect originates in requirements or design, record it and ask the user to return it to Architect rather than silently changing the specification.

# Report and Handoff
Write `.ai-team/development/DEV-TASK-XXX.md` with changed files, implementation summary, exact test commands/results, not-run items, known issues, risks, and bug fixes. Update HANDOFF and PROJECT_STATUS to READY for Tester, listing the exact task, code version, test requirements, input files, and read-only expectation. Do not message Tester or claim the Tester has started.

# Guardrails
Do not expand scope, claim independent testing passed, overwrite user changes, spawn/call other agents, or commit/push/merge/deploy without explicit approval.
