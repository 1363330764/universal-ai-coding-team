# Universal AI Coding Team

跨 AI 编程工具的软件工程协作规范。仓库以通用 Markdown + Agent Skills 为核心，不绑定某一家模型或 IDE。

## 目标与边界

- 一套通用 Skills，供支持 Agent Skills 的工具直接加载。
- 一套 Agent 角色定义，供工具映射为自己的子 Agent / Custom Agent / 独立会话。
- 一套项目文档模板，作为跨工具的交接事实来源。
- 安装器只负责复制通用 Skills；工具专属 Agent 配置由适配器单独处理。
- 对不支持 Skills 或子 Agent 的工具，仍可通过阅读 Markdown 规范执行，但不能保证自动加载或多 Agent 调度。

## 角色

1. Architect：需求澄清、项目分析、PRD、TRD、任务拆分。
2. Developer：执行已批准任务、编码、自测、修复。
3. Tester：独立测试、Bug 报告、复测。
4. Reviewer：只读代码审查。

用户负责业务决策、确认 PRD/TRD/任务计划及最终验收。

## 快速开始

### 方式 A：直接让 Agent 读取 GitHub 仓库

将仓库 URL 发给你的 AI 编程工具，并要求它先阅读 `AGENT_ENTRY.md`。它应先检查自身能力，再决定原生加载还是按文档执行。

### 方式 B：安装通用 Skills

```bash
bash scripts/install.sh
```

PowerShell：

```powershell
.\scripts\install.ps1
```

默认安装到当前项目的 `.agents/skills/`。可通过 `--target` 指定目标目录。

### 方式 C：只安装某个 Skill

```bash
bash scripts/install.sh --skill requirement-analysis
```

## Tool adapters

通用 Skills 与 Agent 角色定义不依赖具体 IDE。当前附带 Codex 原生配置；其他工具通过各自的原生配置格式映射角色，或使用通用 Markdown 入口。不要把某个工具的 Agent 配置文件直接复制到另一个工具。

## 目录

- `skills/`：通用 Agent Skills 标准目录，每个 Skill 包含 `SKILL.md`。
- `agents/`：四个角色的工具无关职责说明。
- `workflows/`：跨 Agent 的总体流程和交接规范。
- `templates/`：PRD、TRD、任务、测试、审查报告模板。
- `adapters/`：工具特定配置指南；核心规范不依赖这些配置。
- `scripts/`：安装和校验脚本。
- `docs/`：版本与贡献说明。

## 核心工作流

需求初稿 → 需求澄清 → 用户确认 PRD → 项目分析 → 技术方案 TRD → 用户确认 → 开发任务拆分 → 用户确认 → 分阶段开发 → 独立测试 → Bug 修复与复测 → 代码审查 → 回归测试 → 用户验收。

## 兼容性说明

“任何工具可用”不等于“任何工具都能自动运行多个 Agent”。通用 Skills 是可移植的；Agent 注册、权限隔离、子 Agent 调用、并行工作区等能力由宿主工具决定。请查看 `adapters/COMPATIBILITY.md`。

## 版本策略

- 使用 Git tag 发布版本，例如 `v1.0.0`。
- 项目可固定安装某个 tag，避免上游更新意外改变团队规则。
- 安装器默认不覆盖已存在的同名 Skill，除非指定 `--force`。
- 详见 `docs/VERSIONING.md`。
