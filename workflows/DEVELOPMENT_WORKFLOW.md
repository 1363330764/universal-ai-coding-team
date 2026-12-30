# Development Workflow

## Stage 1 — Requirement Discovery
Architect receives the user's rough idea, asks focused questions, records confirmed/open decisions, and drafts PRD. No code changes.

**Gate:** user approves PRD.

## Stage 2 — Project Analysis and Technical Design
Architect inspects the actual repository and writes PROJECT_ANALYSIS and TRD. Technical assumptions must be evidenced or marked OPEN.

**Gate:** user approves TRD.

## Stage 3 — Task Planning
Architect splits work into small tasks. Every development task maps to test tasks and acceptance criteria. Dependencies and file overlap are explicit.

**Gate:** user approves TASK_PLAN.

## Stage 4 — Incremental Development
Developer executes one approved task at a time, checks Git status, changes only scoped files, runs relevant checks, and writes a report.

## Stage 5 — Independent Testing
Tester independently derives tests from PRD/TRD/acceptance criteria and executes them. Findings become reproducible Bugs.

## Stage 6 — Fix and Retest
Developer fixes specific Bug IDs. Tester reruns affected cases and necessary regression cases. Repeat until acceptable.

## Stage 7 — Code Review
Reviewer performs read-only diff review. Critical/High findings block merge recommendation until resolved or explicitly accepted by the user.

## Stage 8 — Final Regression and Acceptance
Tester runs broader regression. Reviewer records final review scope. User makes final acceptance and merge decision.

## Handover Contract
Every delegation includes:
- Agent role and task ID
- Input documents
- Allowed write paths
- Forbidden scope
- Expected output
- Acceptance criteria
- Dependencies and concurrency risks

## Concurrency
Parallelize read-only work freely when useful. Parallel code changes only when file scopes do not overlap and the tool provides isolated worktrees/branches. Otherwise serialize.

## Status Vocabulary
- DRAFT
- NEEDS_CONFIRMATION
- APPROVED
- TODO
- IN_PROGRESS
- BLOCKED
- DONE

Test result vocabulary:
- PASS
- FAIL
- BLOCKED
- NOT RUN

BLOCKED and NOT RUN are never PASS.
