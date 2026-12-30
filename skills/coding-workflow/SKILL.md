---
name: coding-workflow
description: Coordinate the universal multi-agent software development workflow from initial requirement discovery through final user acceptance.
---

# Roles
Architect: requirement discovery, project analysis, PRD, TRD, task planning.
Developer: implement one approved task, self-test, fix assigned bugs.
Tester: independent tests, bug reports, retest.
Reviewer: read-only code review.

# Workflow
1. User submits rough idea; Architect clarifies without changing code.
2. Draft PRD; user approves.
3. Analyze repository and create TRD; user approves.
4. Split development tasks and mapped test tasks; user approves.
5. Assign one task to Developer. Parallelize only when write scopes are isolated.
6. Tester independently validates against PRD/TRD/acceptance criteria.
7. FAIL creates a Bug; Developer fixes; Tester retests.
8. After task passes, update status and suggest a Git checkpoint; user controls commit.
9. Reviewer performs read-only review at important milestones and before merge.
10. Tester runs final regression; Reviewer reports final review scope.
11. User makes final acceptance and merge decision.

# Handover Contract
Every delegation specifies role, task ID, input docs, allowed write paths, forbidden scope, expected output, acceptance criteria, dependencies, and concurrency risk.

# Gates
No PRD approval, no technical design. No TRD approval, no task execution plan. No approved task, no implementation. FAIL is not DONE. BLOCKED/NOT RUN is not PASS. Critical/High review findings block merge recommendation until fixed or explicitly accepted by user.

# Safety
No production deploy, destructive production data action, irreversible migration, force Git operation, commit, push, or merge without explicit user approval.
