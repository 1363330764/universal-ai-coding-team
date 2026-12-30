# Project AI Team Workspace

This folder is the shared source of truth for four independent AI role sessions.

## Model
Architect, Developer, Tester, and Reviewer are separate sessions. Each session loads exactly one matching Skill. Each Skill contains its role's complete ordered phase state machine. There is no supervisor Agent and no agent-to-agent messaging. The user switches sessions and approves stage gates.

## Before working
1. Read PROJECT_STATUS.md and HANDOFF.md.
2. Read DECISIONS.md and all inputs referenced by the handoff.
3. Confirm current_role, current_phase, to_role, handoff status, approvals, target code version, and allowed write paths.
4. Execute only the current phase defined in your role Skill. Never skip phases.
5. If any prerequisite is missing or conflicting, stop and mark BLOCKED/WAITING_FOR_USER.

## Documents
- PROJECT_STATUS.md: current role, phase, task, version, blockers, and next role
- HANDOFF.md: current authorized handoff
- DECISIONS.md: user-confirmed decisions
- requirements/: PRD
- architecture/: project analysis and TRD
- tasks/: task plan and task specifications
- development/: developer reports
- testing/: test plans, reports, and Bugs
- reviews/: code review reports

## Rules
Do not message or invoke other sessions. Complete only your current phase, write role-owned outputs/evidence, update HANDOFF and PROJECT_STATUS last, and tell the user which session to open next. Only one session edits shared status files at a time. Do not commit, push, merge, deploy, or perform destructive operations without explicit user approval.
