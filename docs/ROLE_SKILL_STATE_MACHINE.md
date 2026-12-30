# Role Skill State Machine

## Why this exists
The repository has exactly four role Skills. Each Skill is self-contained and contains all phases for its role. A Skill is a role playbook, not an instruction to perform every phase at once.

## Four role mapping
| Independent session | Load exactly one Skill | Responsibility |
|---|---|---|
| Architect | `skills/architect/SKILL.md` | Requirement discovery, PRD, project analysis, TRD, task planning |
| Developer | `skills/developer/SKILL.md` | Approved implementation and assigned Bug fixes |
| Tester | `skills/tester/SKILL.md` | Independent tests, Bug reports, retest, regression |
| Reviewer | `skills/reviewer/SKILL.md` | Read-only review |

## How a role decides what to do
At the beginning of every work session:
1. Read `.ai-team/PROJECT_STATUS.md` and `.ai-team/HANDOFF.md`.
2. Read the role's own Skill and every referenced input document.
3. Match `current_role`, `current_phase`, `to_role`, handoff status, task approval, target code version, and allowed write paths.
4. Execute only the phase named by `current_phase`.
5. Do not infer the phase from conversation history and do not execute another role's work.

## Phase execution contract
Every phase must specify:
- **Entry conditions:** required previous phase, documents, approvals, and code version.
- **Allowed actions:** what this role may do now.
- **Forbidden actions:** what must not happen in this phase.
- **Outputs:** exact documents, code changes, and evidence.
- **Exit criteria:** objective conditions that prove the phase is complete.
- **Next state:** next phase, waiting state, blocked state, or next role.

A phase transition is legal only when all exit criteria are satisfied. Write outputs first, then update the shared status files. Never mark a phase complete merely because the model generated a response.

## Approval gates
- PRD must be explicitly approved before Architect starts project-specific technical design.
- TRD must be explicitly approved before task planning.
- Task plan and task scope must be explicitly approved before Developer changes product code.
- Tester must test the exact code version identified in the handoff.
- Critical/High review findings must be fixed or explicitly accepted by the user.
- User alone decides commit, push, merge, deployment, and destructive operations.

## Shared state
`PROJECT_STATUS.md` is the current state snapshot. `HANDOFF.md` is the one currently authorized transfer of work. `DECISIONS.md` records only decisions explicitly confirmed by the user.

Recommended fields:
- `current_role`: USER / Architect / Developer / Tester / Reviewer
- `current_phase`: exact phase ID from the role Skill
- `phase_status`: NOT_STARTED / IN_PROGRESS / WAITING_FOR_USER / BLOCKED / DONE
- `current_handoff_id`, `next_role`, `active_task_ids`
- `current_branch`, `current_commit_or_version`
- `user_decisions_required`, `blockers`, `last_updated`

HANDOFF must specify from/to role, phase, task IDs, approval, target version, inputs, requested action, allowed/forbidden paths, acceptance criteria, expected outputs, blockers, and the next instruction for the user.

## State meanings
- `DRAFT`: being prepared; not executable.
- `WAITING_FOR_USER`: an explicit user decision or approval is required.
- `READY`: all entry conditions are met; receiving role may start.
- `IN_PROGRESS`: receiving role has started the authorized work.
- `BLOCKED`: missing prerequisite or unresolved conflict; no forward progress.
- `DONE`: this handoff/phase is complete; it does not mean the whole project is released.

Test results: `PASS` only with execution evidence; `FAIL` requires a demonstrated mismatch; `BLOCKED` and `NOT RUN` are never PASS.

## No supervisor / manual handoff
No Agent invokes or messages another session. The current role writes its report, updates HANDOFF and PROJECT_STATUS as the final operation, tells the user which session to open and what to ask, then stops. The user switches sessions.

## Concurrency
Only one session may write `HANDOFF.md` and `PROJECT_STATUS.md` at a time. Role output directories have role ownership. Overlapping product-code work is serialized unless separate worktrees/branches are used.
