# Independent-Session Development Workflow

## Collaboration Model

本项目采用 **4 个独立长期会话 + 共享项目文档 + 用户手动切换会话** 的协作模式。

- Architect、Developer、Tester、Reviewer 分别是独立会话，不是由主 Agent 创建的子 Agent。
- 不设 Lead、Supervisor 或主 Agent；不存在 Agent 自动调度其他 Agent 的要求。
- Agent 之间不直接发送消息。交接通过项目目录中的正式文档完成。
- 用户是项目负责人，负责确认阶段成果，并将下一步任务交给对应会话。
- 各会话可以长期保留，但每次开始工作都必须重新读取共享文档中的最新状态，不能依赖旧聊天上下文。

## Project Handoff Workspace

在项目根目录使用 `.ai-team/` 保存协作文档。模板见 `templates/`。

- `README.md`：说明团队协作规则和文档入口。
- `PROJECT_STATUS.md`：项目当前阶段、任务状态和最近更新。
- `HANDOFF.md`：当前唯一有效交接，说明谁可以接手、做什么、读什么、写什么。
- `DECISIONS.md`：用户确认的业务/技术决策及日期。
- `requirements/PRD.md`
- `architecture/PROJECT_ANALYSIS.md`、`architecture/TRD.md`
- `tasks/TASK_PLAN.md`、`tasks/TASK-XXX.md`
- `development/DEV-TASK-XXX.md`
- `testing/TEST-TASK-XXX.md`、`testing/BUG-XXX.md`
- `reviews/REVIEW-XXX.md`

## Stage 1 — Requirement Discovery (Architect Session)

Architect asks focused questions, records CONFIRMED/OPEN/OUT_OF_SCOPE/ASSUMPTION, and drafts PRD. No product-code changes.

**Gate:** user approves PRD. Architect writes the approved PRD, updates PROJECT_STATUS and HANDOFF to identify the next Architect activity (project analysis/design), then stops.

## Stage 2 — Project Analysis and Technical Design (Architect Session)

The same or a new Architect session reads the approved PRD and actual repository, then writes PROJECT_ANALYSIS and TRD. Unknown facts are OPEN, not guesses.

**Gate:** user approves TRD. Architect updates HANDOFF for task planning and stops.

## Stage 3 — Task Planning (Architect Session)

Architect creates small development tasks and mapped test tasks, with dependencies, non-overlapping write scopes, acceptance criteria, and definition of done.

**Gate:** user approves TASK_PLAN. Architect updates HANDOFF to make the first eligible task available to Developer and stops.

## Stage 4 — Incremental Development (Developer Session)

User opens the independent Developer session and asks it to read the current HANDOFF. Developer verifies the handoff is addressed to Developer and the task is APPROVED/READY, reads all referenced inputs, checks Git status, then implements only the assigned task. It writes a development report and updates HANDOFF for Tester. It does not message Tester.

## Stage 5 — Independent Testing (Tester Session)

User opens the independent Tester session. Tester reads HANDOFF and the approved requirements, task, implementation report, and code. Tester independently designs and executes tests. It writes a test report and, on failure, reproducible Bug documents; then updates HANDOFF for Developer (fix) or Reviewer (if passed). Tester does not modify product code or message Developer.

## Stage 6 — Fix and Retest

User switches to Developer and assigns the Bug IDs listed in HANDOFF. Developer fixes only those bugs, updates its report and HANDOFF for Tester. User switches back to Tester for retest. Repeat until PASS or explicitly BLOCKED.

## Stage 7 — Code Review (Reviewer Session)

After tests pass, user opens Reviewer. Reviewer reads HANDOFF, the target Git diff, PRD/TRD/task, development report, and test report. Reviewer is read-only and writes a review report. Critical/High findings are handed back through HANDOFF for Developer; otherwise HANDOFF moves to final regression/acceptance.

## Stage 8 — Final Regression and Acceptance

Tester performs final regression when requested and records evidence. User reviews all outputs and decides acceptance, commit, merge, and deployment. No Agent performs those actions without explicit user approval.

## Handoff Contract

Every HANDOFF must specify:
- Handoff ID and current status
- From role / to role
- Task ID(s) and exact requested action
- Required input documents with paths and versions/commit references when available
- Allowed write paths and forbidden scope
- Acceptance criteria and expected output files
- Dependencies, blockers, risks, and test requirements
- Whether user approval is required before proceeding

Valid handoff statuses: DRAFT, WAITING_FOR_USER, READY, IN_PROGRESS, BLOCKED, DONE. Only the user moves the workflow to another session; an Agent may prepare a READY handoff but cannot assume the next Agent has started.

## Concurrency and File Ownership

- One active writer for HANDOFF.md and PROJECT_STATUS.md at a time.
- Each role writes its own output area.
- Developer tasks with overlapping files or shared contracts must be serialized unless isolated worktrees/branches are deliberately prepared.
- Tester and Reviewer are read-only against product code by default.
- If another session may be editing the same file, stop and ask the user to resolve ownership.

## Status Vocabulary

Document: DRAFT / NEEDS_CONFIRMATION / APPROVED.
Task: TODO / READY / IN_PROGRESS / BLOCKED / DONE.
Test: PASS / FAIL / BLOCKED / NOT RUN.
Handoff: DRAFT / WAITING_FOR_USER / READY / IN_PROGRESS / BLOCKED / DONE.

BLOCKED and NOT RUN are never PASS. FAIL is not DONE.
