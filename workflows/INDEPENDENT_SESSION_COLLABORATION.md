# Independent Session Collaboration

## Model
Four independent role sessions, four role Skills, one stage state machine per Skill, and one shared project handoff workspace. There is no supervisor Agent and no agent-to-agent messaging.

## One Role = One Skill
- Architect loads only `architect`.
- Developer loads only `developer`.
- Tester loads only `tester`.
- Reviewer loads only `reviewer`.

Each Skill contains its role's full ordered workflow. It must not be split into separate stage Skills. A role session performs only the phase recorded in shared project state.

## Stage Execution Contract
For every phase, the Skill defines:
- phase name and order;
- preconditions and required approvals;
- allowed actions and forbidden actions;
- required output files/evidence;
- objective exit criteria;
- next phase or next role.

At session start, read PROJECT_STATUS and HANDOFF. Check role, phase, handoff recipient/status, approvals, code version, inputs, and write permissions. Execute only the current phase. Never skip forward. If a precondition is false or unknown, stop and mark BLOCKED/WAITING_FOR_USER. After satisfying exit criteria, write outputs, update shared state, tell the user what session to open next, and stop.

## Project Bootstrap
At project start, create `.ai-team/` from repository templates only after confirming the project root. Do not overwrite existing project documents. Include README.md, PROJECT_STATUS.md, HANDOFF.md, DECISIONS.md and role output folders.

## Handoff Protocol
1. Current role reads README, PROJECT_STATUS, HANDOFF, DECISIONS, and all referenced inputs.
2. It verifies to_role, phase, status, task approval, target code version, and write permissions.
3. It performs only the assigned phase/task.
4. It writes role-specific outputs and evidence.
5. It updates HANDOFF and PROJECT_STATUS as the final operation.
6. It tells the user which independent session to open and what instruction to give it.
7. It stops. It does not message or invoke another session.

## Single-Writer Rule
Only one session may edit HANDOFF.md and PROJECT_STATUS.md at a time. Role-specific output folders have separate ownership. Shared code changes must be serialized unless isolated worktrees/branches are used.

## State Vocabulary
Handoff: DRAFT / WAITING_FOR_USER / READY / IN_PROGRESS / BLOCKED / DONE.
Document: DRAFT / NEEDS_CONFIRMATION / APPROVED.
Task: TODO / READY / IN_PROGRESS / BLOCKED / DONE.
Test: PASS / FAIL / BLOCKED / NOT RUN. BLOCKED and NOT RUN are never PASS; FAIL is not DONE.
