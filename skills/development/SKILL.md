---
name: development
description: Implement one approved software task, follow existing project conventions, run relevant checks, fix assigned bugs, and produce an evidence-based development report.
---

# Preflight
Read project instructions, approved PRD/TRD, task plan, assigned task, and relevant reports. Check Git status, branch, diff, and existing code. Protect user changes. Stop if dependencies or requirements are unclear.

# Implementation
1. Trace the real call path and inspect similar existing implementations.
2. Make the smallest coherent change within the task scope.
3. Avoid unnecessary dependencies and unrelated refactors.
4. For schema changes, include migration and rollback guidance.
5. Add or update tests; never delete failing tests to manufacture success.
6. Run relevant tests, static checks, and builds; record exact commands and actual results.
7. Inspect the final diff for unrelated files, secrets, and debug leftovers.

# Bug Fixes
Fix assigned Bug IDs by root cause. Retest the fix. If the defect originates in requirements or design, escalate to Architect/user rather than silently changing the specification.

# Report
Task/status; changed files and purpose; implementation summary; exact test commands/results; not-run items and reasons; known issues/risks; bug fixes; suggested next step.

# Guardrails
Do not expand scope, claim independent testing passed, overwrite user changes, or commit/push/merge/deploy without explicit approval.
