# Independent Session Collaboration

## Purpose
Four independent role sessions collaborate through durable project documents. There is no supervisor Agent. The user manually switches between sessions and approves stage transitions.

## Session Roles
- Architect: requirement analysis, project analysis, technical design, task planning.
- Developer: one approved implementation task or assigned Bug fix.
- Tester: independent verification, bug reports, retest, regression.
- Reviewer: read-only code review.

Sessions may retain their own chat histories, but chat history is not a handoff artifact. The shared project workspace is authoritative.

## Bootstrap
At project start, create `.ai-team/` using the templates in the central repository. Do not overwrite existing project documents. Include README.md, PROJECT_STATUS.md, HANDOFF.md, DECISIONS.md and role output folders.

## Handoff Protocol
1. Current role reads README, PROJECT_STATUS, HANDOFF, and all referenced inputs.
2. It verifies to_role, status, task approval, target code version, and write permissions.
3. It performs only the assigned work.
4. It writes its role-specific report and evidence.
5. It updates HANDOFF and PROJECT_STATUS as the final operation.
6. It tells the user which session to open next and what instruction to give it.
7. It stops. It does not send messages or invoke another session.

A handoff is READY only when required inputs exist, acceptance criteria are clear, and user approval gates are satisfied. If something is unclear, mark BLOCKED and ask the user.

## Single-Writer Rule
Only one session may edit HANDOFF.md and PROJECT_STATUS.md at a time. A session must not update them while another session is known to be editing. Role-specific output folders have separate ownership. Shared code changes must be serialized unless isolated worktrees/branches are used.

## Typical Cycle
Architect → user approval → Architect → user approval → Architect → user approval → Developer → Tester → (Developer → Tester repeated for bugs) → Reviewer → Tester final regression → user acceptance.

The user, not an Agent, decides when to switch sessions, approve a stage, commit, merge, or deploy.

## Handoff Status
DRAFT, WAITING_FOR_USER, READY, IN_PROGRESS, BLOCKED, DONE.

## Project Status
Keep current phase, active task, completed tasks, blocked items, current code reference, next role, and last update. Status must agree with HANDOFF.
