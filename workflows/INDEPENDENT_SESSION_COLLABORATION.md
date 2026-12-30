# Independent Session Collaboration

## Model
Four independent role sessions, four role Skills, one ordered phase state machine per Skill, and one shared project handoff workspace. There is no supervisor Agent and no agent-to-agent messaging.

## One Role = One Skill
- Architect loads only `skills/architect/SKILL.md`.
- Developer loads only `skills/developer/SKILL.md`.
- Tester loads only `skills/tester/SKILL.md`.
- Reviewer loads only `skills/reviewer/SKILL.md`.

Each Skill is self-contained and includes the complete ordered workflow for its role. Do not split phases into separate Skills or load all four Skills into one role session.

## How phase order is enforced
At the beginning of each task, the role session reads `.ai-team/PROJECT_STATUS.md` and `.ai-team/HANDOFF.md`, then validates:
- current_role and current_phase;
- handoff recipient and status;
- user approvals and task status;
- target branch/commit/version;
- required input documents and allowed write paths.

The session executes only the phase named by current_phase. Every phase has entry conditions, allowed actions, forbidden actions, required outputs, objective exit criteria, and a defined next state. A phase transition is legal only after its exit criteria are met. Missing or conflicting prerequisites mean WAITING_FOR_USER or BLOCKED, never an assumed transition.

## Role phase sequences
- Architect: A1 requirement discovery → A2 PRD draft/approval → A3 project analysis → A4 TRD draft/approval → A5 task planning/approval → A6 Developer handoff.
- Developer: D1 task intake → D2 codebase inspection → D3 implementation → D4 self-check → D5 report/Tester handoff. Assigned Bug fixes use D6.
- Tester: T1 test intake → T2 test design → T3 execution → T4 Bug reporting → T5 report/handoff; T6 retest/regression; T7 final regression.
- Reviewer: R1 review intake → R2 requirement/context review → R3 technical review → R4 findings/report → R5 handoff.

## Project Handoff Workspace
In the project root, use `.ai-team/`:
- `README.md`: collaboration guide
- `PROJECT_STATUS.md`: current role, phase, task, and code version
- `HANDOFF.md`: the single active handoff
- `DECISIONS.md`: decisions explicitly confirmed by the user
- `requirements/PRD.md`
- `architecture/PROJECT_ANALYSIS.md`, `architecture/TRD.md`
- `tasks/TASK_PLAN.md`, `tasks/TASK-XXX.md`
- `development/DEV-TASK-XXX.md`
- `testing/TEST-PLAN-XXX.md`, `testing/TEST-TASK-XXX.md`, `testing/BUG-XXX.md`
- `reviews/REVIEW-XXX.md`

## Approval gates
- PRD approval is required before project-specific technical design.
- TRD approval is required before task planning.
- Task plan and task scope approval is required before implementation.
- Tester must verify the exact code version identified in the handoff.
- Critical/High review findings must be resolved or explicitly accepted by the user.
- User alone decides commit, push, merge, and deployment.

## Handoff contract
HANDOFF records handoff_id, status, from_role, to_role, phase, task_ids, user_approval, target version, input files, requested action, allowed/forbidden paths, acceptance criteria, expected outputs, dependencies, blockers, risks, and the next step for the user.

Statuses: DRAFT / WAITING_FOR_USER / READY / IN_PROGRESS / BLOCKED / DONE.
Document: DRAFT / NEEDS_CONFIRMATION / APPROVED.
Task: TODO / READY / IN_PROGRESS / BLOCKED / DONE.
Test: PASS / FAIL / BLOCKED / NOT RUN.

## Single-writer and safety
Only one session edits HANDOFF.md and PROJECT_STATUS.md at a time. Role output folders have separate ownership. Overlapping code scopes are serialized unless isolated worktrees/branches are used. Tester and Reviewer are read-only against product code by default. BLOCKED/NOT RUN are never PASS; FAIL is not DONE. No commit/push/merge/deploy, destructive data operation, or force Git operation without explicit user approval.

## Manual handoff
The current role writes its outputs and evidence, updates HANDOFF and PROJECT_STATUS last, tells the user which independent session to open and what instruction to give it, then stops. It never invokes or messages another session.
