# Universal AI Coding Team

跨 AI 编程工具的软件工程协作规范。仓库以通用 Markdown + Agent Skills 为核心，不绑定某一家模型或 IDE。

## 一句话安装到当前项目

在支持 GitHub 读取和项目文件写入的 AI 编程工具中，发送：

> 请按照这个仓库的 `INSTALL_SKILLS.md`，把 Skills 安装到当前项目，不要克隆整个仓库，不要覆盖已有 Skills：https://github.com/1363330764/universal-ai-coding-team

Agent 应先检查当前工具的原生 Skills 目录和发现机制，再按 `INSTALL_SKILLS.md` 执行。不同工具的目录、刷新方式和手动调用方式可能不同；不支持原生 Skills 的工具不能保证显示在技能选择器中。

## 目标与边界

- 一套通用 Skills，供支持 Agent Skills 的工具直接加载。
- 一套 Agent 角色定义，供工具映射为自己的子 Agent / Custom Agent / 独立会话。
- 一套项目文档模板，作为跨工具的交接事实来源。
- 对不支持 Skills 或子 Agent 的工具，仍可通过阅读 Markdown 规范执行，但不能保证自动加载或多 Agent 调度。

## 角色

1. Architect：需求澄清、项目分析、PRD、TRD、任务拆分。
2. Developer：执行已批准任务、编码、自测、修复。
3. Tester：独立测试、Bug 报告、复测。
4. Reviewer：只读代码审查。

用户负责业务决策、确认 PRD/TRD/任务计划及最终验收。

## 核心工作流

需求初稿 → 需求澄清 → 用户确认 PRD → 项目分析 → 技术方案 TRD → 用户确认 → 开发任务拆分 → 用户确认 → 分阶段开发 → 独立测试 → Bug 修复与复测 → 代码审查 → 回归测试 → 用户验收。

## 目录

- `skills/`：通用 Agent Skills，每个 Skill 包含 `SKILL.md`。
- `agents/`：四个角色的工具无关职责说明。
- `workflows/`：跨 Agent 总体流程和交接规范。
- `templates/`：PRD、TRD、任务、测试、审查报告模板。
- `adapters/`：工具特定配置指南。
- `scripts/`：本地复制安装及校验脚本。
- `INSTALL_SKILLS.md`：让 AI 编程工具自助下载并安装 Skills 的操作规范。

## 兼容性说明

Agent Skills 定义 Skill 文件格式，不强制所有工具使用相同安装目录。自动发现、技能菜单、斜杠调用和多 Agent 能力由宿主工具决定。请查看 `adapters/COMPATIBILITY.md`。
