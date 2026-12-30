---
name: task-planning
description: Break approved PRD and TRD into small executable development tasks with dependencies, acceptance criteria, risk notes, and mapped test tasks.
---

# Preconditions
PRD and TRD must be user-approved.

# Principles
- One clear outcome per task.
- Explicit scope and non-scope.
- Dependencies must be acyclic and ordered.
- Every development task maps to one or more test tasks.
- Tasks touching the same files or shared contracts must not run in parallel.
- Keep tasks independently verifiable; avoid a single task for an entire large feature.

# Task Fields
ID/name/status; linked PRD requirements and TRD sections; goal; scope/non-scope; dependencies; likely modules/files (verify before editing); implementation steps; acceptance criteria; test task IDs and coverage; risks/migration/rollback; definition of done.

# Outputs
Create TASK_PLAN.md and tasks/TASK-XXX.md with dependency order, safe parallelization notes, critical path, and development-to-test mapping.

# Guardrails
Do not code. Do not alter approved PRD/TRD. Do not silently include unresolved requirements.
