# Universal AI Coding Team

跨 AI 编程工具的软件工程协作规范，采用 **4 个独立角色会话 + 4 个角色 Skill + 阶段状态机 + 共享文档交接**。不绑定某一家模型或 IDE。

## 核心协作方式
- 只有四个角色 Skill：`architect`、`developer`、`tester`、`reviewer`。
- 一个独立会话固定一个角色，只加载一个对应 Skill。
- 每个 Skill 内含该角色完整的有序阶段流程；每次只执行共享状态指定的当前阶段，不跳阶段。
- 不设 Lead/Supervisor/主 Agent；Agent 不创建子 Agent，也不直接向其他会话发送消息。
- 用户负责切换会话、确认阶段成果和决定下一步。
- Agent 之间只通过当前项目的 `.ai-team/` 共享文档交接。聊天历史不是交接依据。

## 四个角色
| Skill | 角色职责 | 内部阶段 |
|---|---|---|
| `architect` | 需求澄清、PRD、项目分析、TRD、任务拆分 | 需求发现 → PRD审批 → 项目分析 → TRD审批 → 任务规划 → Developer交接 |
| `developer` | 已批准任务开发、自测、Bug修复 | 任务接收 → 代码检查 → 实现 → 自检 → 开发报告/Tester交接 |
| `tester` | 独立测试、Bug报告、复测、回归 | 测试接收 → 用例设计 → 执行 → Bug报告 → 交接 → 复测/最终回归 |
| `reviewer` | 只读代码审查 | 审查接收 → 需求上下文核对 → 技术审查 → 报告 → 交接 |

## 阶段如何保证顺序
每个 Skill 都定义阶段顺序、进入条件、允许/禁止动作、输出物、退出条件和下一状态。Agent 每次开工读取 `.ai-team/PROJECT_STATUS.md` 与 `HANDOFF.md`，只执行 `current_phase` 指定阶段。条件不满足时必须 WAITING_FOR_USER 或 BLOCKED，不能自行跳过。详细规则见 [ROLE_SKILL_STATE_MACHINE.md](docs/ROLE_SKILL_STATE_MACHINE.md)。

## 一句话安装
在支持 GitHub 读取和项目文件写入的 AI 编程工具中发送：

> 请按照仓库的 `INSTALL_SKILLS.md`，把四个角色 Skills 安装到当前项目，不要克隆整个仓库，不要覆盖已有 Skills：https://github.com/1363330764/universal-ai-coding-team

## 总体流程
用户提出需求 → Architect 澄清并输出 PRD → 用户批准 → Architect 分析代码库并输出 TRD → 用户批准 → Architect 拆分任务和测试任务 → 用户批准 → Developer 开发 → Tester 独立测试 → Bug 时 Developer 修复、Tester 复测 → Reviewer 只读审查 → Tester 最终回归 → 用户验收。

## 项目交接目录
项目启动时按需建立 `.ai-team/`：
- `README.md`：当前项目协作入口
- `PROJECT_STATUS.md`：当前阶段和任务状态
- `HANDOFF.md`：唯一有效交接
- `DECISIONS.md`：用户确认的决策
- `requirements/`、`architecture/`、`tasks/`、`development/`、`testing/`、`reviews/`：各角色成果

模板见 `templates/`，详细规则见 `workflows/INDEPENDENT_SESSION_COLLABORATION.md` 和 `docs/ROLE_SKILL_STATE_MACHINE.md`。

## 目录
- `skills/architect/`、`skills/developer/`、`skills/tester/`、`skills/reviewer/`：四个完整角色 Skills。
- `agents/`：四个独立会话角色说明。
- `workflows/`：协作工作流和交接规范。
- `docs/ROLE_SKILL_STATE_MACHINE.md`：四个角色统一的阶段状态机规则。
- `templates/`：PRD、TRD、任务、测试、审查及交接模板。
- `adapters/`：工具特定配置指南。
- `scripts/`：安装及校验脚本。
- `INSTALL_SKILLS.md`：AI 工具自助安装指南。

## 兼容性
不同工具的 Skills 目录、会话持久性和文件访问能力不同。只要多个会话能访问同一项目文件，就可以按共享文档交接。并行写入仍需遵守文件所有权和 Git 隔离规则。
