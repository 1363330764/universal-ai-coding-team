# Universal AI Coding Team

跨 AI 编程工具的软件工程协作规范，采用 **独立会话 + 共享项目文档交接** 模式，不绑定某一家模型或 IDE。

## 核心协作方式
- Architect、Developer、Tester、Reviewer 是四个独立、长期使用的会话。
- 不设 Lead/Supervisor/主 Agent；Agent 不创建子 Agent，也不直接向其他会话发送消息。
- 用户负责切换会话、确认阶段成果和决定下一步。
- Agent 之间只通过当前项目的 `.ai-team/` 共享文档交接。
- 每个会话开始工作前都读取最新 HANDOFF 和项目状态，不能依赖其他会话的聊天历史。

## 一句话安装 Skills
在支持 GitHub 读取和项目文件写入的 AI 编程工具中，发送：

> 请按照这个仓库的 `INSTALL_SKILLS.md`，把 Skills 安装到当前项目，不要克隆整个仓库，不要覆盖已有 Skills：https://github.com/1363330764/universal-ai-coding-team

## 角色
1. Architect：需求澄清、项目分析、PRD、TRD、任务拆分。
2. Developer：执行已批准任务、编码、自测、修复。
3. Tester：独立测试、Bug 报告、复测。
4. Reviewer：只读代码审查。

## 总体流程
用户提出需求 → Architect 澄清并输出 PRD → 用户批准 → Architect 输出项目分析和 TRD → 用户批准 → Architect 拆分任务和测试映射 → 用户批准 → 用户切换到 Developer 开发 → 用户切换到 Tester 独立测试 → Bug 时切回 Developer 修复并由 Tester 复测 → 用户切换到 Reviewer 审查 → 最终回归和用户验收。

## 项目交接目录
项目启动时按需建立 `.ai-team/`：
- `README.md`：当前项目协作入口
- `PROJECT_STATUS.md`：当前阶段和任务状态
- `HANDOFF.md`：唯一有效的当前交接
- `DECISIONS.md`：用户确认的决策
- `requirements/`、`architecture/`、`tasks/`、`development/`、`testing/`、`reviews/`：各角色成果

模板见 `templates/`，详细规则见 `workflows/INDEPENDENT_SESSION_COLLABORATION.md`。

## 目录
- `skills/`：通用 Agent Skills。
- `agents/`：四个独立会话角色定义。
- `workflows/`：协作工作流和交接规范。
- `templates/`：PRD、TRD、任务、测试、审查及交接模板。
- `adapters/`：工具特定配置指南。
- `scripts/`：安装及校验脚本。
- `INSTALL_SKILLS.md`：AI 工具自助安装指南。

## 兼容性
不同工具的 Skills 目录、会话持久性和文件访问能力不同。该体系不要求工具支持子 Agent 或 Agent-to-Agent 消息；只要多个会话能访问同一项目文件，就可以按共享文档交接。并行写入仍需遵守文件所有权和 Git 隔离规则。
