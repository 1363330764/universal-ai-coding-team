---
name: coding-workflow
description: Follow the independent-session AI software development workflow using shared project handoff documents; no supervisor or agent-to-agent messaging.
---

# Collaboration Model
This workflow uses four separate, persistent role sessions: Architect, Developer, Tester, Reviewer. There is no Lead/Supervisor or master Agent. Agents do not spawn, call, or message one another. The user is the project coordinator and switches between sessions. Shared project documents are the sole source of truth for handoffs.

# Project Workspace
Use `.ai-team/` in the project root:
- `README.md`: collaboration instructions
- `PROJECT_STATUS.md`: current project/phase/task state
- `HANDOFF.md`: single active handoff
- `DECISIONS.md`: user-confirmed decisions
- `requirements/`, `architecture/`, `tasks/`, `development/`, `testing/`, `reviews/`: role outputs

If the workspace does not exist, create it from repository templates only after confirming the project root. Do not overwrite existing documents.

# Start Every Session
1. Identify your role from the user's instruction/current session setup.
2. Read `.ai-team/README.md`, `PROJECT_STATUS.md`, and `HANDOFF.md`.
3. Verify that HANDOFF.to_role matches your role and status is READY.
4. Read every referenced input document and verify task approval, target version, and acceptance criteria.
5. If handoff is missing, stale, conflicting, or addressed to another role, stop and ask the user. Never infer work from another session's chat history.

# Workflow
1. Architect clarifies requirements and drafts PRD; user approves.
2. Architect analyzes the real repository and drafts PROJECT_ANALYSIS/TRD; user approves.
3. Architect creates TASK_PLAN and task files mapping each development task to tests; user approves.
4. Architect writes a READY handoff addressed to Developer and stops.
5. User switches to Developer. Developer implements one approved task, self-tests, writes a development report, and hands off to Tester.
6. User switches to Tester. Tester independently tests. FAIL creates a Bug and a READY handoff to Developer; PASS hands off to Reviewer or final regression as specified.
7. User switches to Developer for bug fixes, then Tester for retest. Repeat as needed.
8. User switches to Reviewer after tests pass. Reviewer performs read-only review and writes findings. Critical/High findings hand off to Developer; otherwise hand off to final regression/acceptance.
9. Tester performs final regression when requested. User performs final acceptance and decides commit/merge/deploy.

# Handoff Document Contract
Every handoff records:
- handoff_id, status, from_role, to_role, updated_at
- task_ids and exact action requested
- user_approval reference/status
- input_files and target code version/base/head
- allowed_write_paths and forbidden_scope
- acceptance_criteria and expected_outputs
- dependencies, blockers, risks, next_step

Statuses: DRAFT, WAITING_FOR_USER, READY, IN_PROGRESS, BLOCKED, DONE. A READY handoff is an invitation for the user to switch to the named session; it does not start that session automatically.

# Role Boundaries
- Architect: no product-code implementation.
- Developer: only assigned approved task/Bug scope; no independent PASS declaration.
- Tester: default read-only product code; test and report only.
- Reviewer: read-only diff review.
- All roles: no agent-to-agent messaging, no sub-agent spawning, no autonomous stage switching, no assumptions about another session's state.

# Concurrency and Safety
Only one session edits HANDOFF.md and PROJECT_STATUS.md at a time. Never allow overlapping write scopes without isolated worktrees/branches. Protect existing user changes. No commit, push, merge, deployment, destructive data operation, or force Git operation without explicit user approval. BLOCKED/NOT RUN are never PASS; FAIL is not DONE.
