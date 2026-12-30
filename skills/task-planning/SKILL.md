---
name: task-planning
description: Break approved PRD and TRD into small executable development tasks with dependencies, acceptance criteria, mapped test tasks, and handoff instructions for independent sessions.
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
ID/name/status; linked PRD requirements and TRD sections; goal; scope/non-scope; dependencies; likely modules/files (verify before editing); implementation steps; acceptance criteria; test task IDs and coverage; risks/migration/rollback; definition of done; allowed write paths; forbidden scope; expected report path.

# Outputs
Create `.ai-team/tasks/TASK_PLAN.md` and `.ai-team/tasks/TASK-XXX.md` with dependency order, safe parallelization notes, critical path, and development-to-test mapping.

# Handoff
After user approval of TASK_PLAN, update PROJECT_STATUS and HANDOFF with the first READY task addressed to Developer, including all input documents, allowed write paths, acceptance criteria, test mapping, and target branch/commit when known. Do not dispatch Developer; the user opens that independent session.

# Guardrails
Do not code. Do not alter approved PRD/TRD. Do not silently include unresolved requirements.
