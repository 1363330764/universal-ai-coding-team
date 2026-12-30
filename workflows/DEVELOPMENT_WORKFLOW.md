# Independent-Session Development Workflow

## Collaboration Model
四个独立长期会话：Architect、Developer、Tester、Reviewer。每个会话只加载一个同名角色 Skill。Skill 内部包含完整阶段状态机；会话每次只执行当前阶段。

- 不设 Lead、Supervisor 或主 Agent。
- Agent 不创建子 Agent、不互相发送消息。
- 用户负责切换会话、批准阶段成果、决定 commit/merge/deploy。
- `.ai-team/` 是唯一正式交接渠道；聊天记录不是交接依据。

## Role-to-Skill Mapping
| Session | Single Skill |
|---|---|
| Architect | `architect` |
| Developer | `developer` |
| Tester | `tester` |
| Reviewer | `reviewer` |

## Stage State Machine
每个角色 Skill 必须定义并执行：
1. 阶段顺序（phase sequence）
2. 进入条件（preconditions）
3. 当前阶段允许执行的动作
4. 必须产出的文件/证据
5. 退出条件（exit criteria）
6. 下一阶段或下一角色

每次开始工作先读取 PROJECT_STATUS 和 HANDOFF，确认 current_phase、current_role、to_role、status、任务批准、目标代码版本和允许写入范围。只执行当前阶段。条件不满足时 BLOCKED 或 WAITING_FOR_USER，不能跳步。阶段完成后写入成果，再更新共享状态并停止。

## Project Handoff Workspace
在项目根目录使用 `.ai-team/`：
- `README.md`：协作说明
- `PROJECT_STATUS.md`：当前阶段、角色、任务和代码版本
- `HANDOFF.md`：唯一有效交接
- `DECISIONS.md`：用户确认的决策
- `requirements/PRD.md`
- `architecture/PROJECT_ANALYSIS.md`、`architecture/TRD.md`
- `tasks/TASK_PLAN.md`、`tasks/TASK-XXX.md`
- `development/DEV-TASK-XXX.md`
- `testing/TEST-TASK-XXX.md`、`testing/BUG-XXX.md`
- `reviews/REVIEW-XXX.md`

## End-to-End Flow
Architect: requirement discovery → PRD draft/approval → project analysis → TRD draft/approval → task planning/approval → Developer handoff.
Developer: task intake → codebase inspection → implementation → self-check → development report → Tester handoff.
Tester: test intake → test design → execution → Bug/report → Developer handoff or Reviewer handoff → retest/final regression.
Reviewer: review intake → requirement/context review → technical review → findings/report → Developer fix handoff or final regression/acceptance.
User performs final acceptance and controls release actions.

## Approval Gates
- PRD approval is required before project-specific technical design.
- TRD approval is required before task planning.
- Task plan approval is required before implementation.
- A task/Bug must be explicitly assigned and approved before Developer work.
- Test evidence must match the exact target code version.
- Critical/High review findings must be resolved or explicitly accepted by the user before proceeding.
- User alone decides commit, push, merge, and deployment.

## Handoff Contract
Every HANDOFF records:
- handoff_id, status, from_role, to_role, phase
- task_ids, exact requested action, user_approval
- target_branch/commit
- input_files, allowed_write_paths, forbidden_scope
- acceptance_criteria, expected_outputs
- dependencies, blockers, risks, next_step_for_user

Statuses: DRAFT, WAITING_FOR_USER, READY, IN_PROGRESS, BLOCKED, DONE.
Document: DRAFT / NEEDS_CONFIRMATION / APPROVED.
Task: TODO / READY / IN_PROGRESS / BLOCKED / DONE.
Test: PASS / FAIL / BLOCKED / NOT RUN.

## Concurrency and Safety
- Only one session edits HANDOFF.md and PROJECT_STATUS.md at a time.
- Each role writes its own output area.
- Overlapping code scopes are serialized unless isolated worktrees/branches are used.
- Tester and Reviewer are read-only against product code by default.
- BLOCKED/NOT RUN are never PASS; FAIL is not DONE.
- Protect existing user changes. No commit/push/merge/deploy, destructive data operation, or force Git operation without explicit user approval.
