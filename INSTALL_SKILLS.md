# INSTALL_SKILLS.md — 自助安装指南

本文件用于让任意 AI 编程工具把本仓库的四个角色 Skills 安装到当前项目。无需克隆整个仓库。

仓库地址：`https://github.com/1363330764/universal-ai-coding-team`
Skills 源目录：`skills/`

## 当前四个角色 Skills
- `architect`：需求分析、PRD、项目分析、TRD、任务拆分。
- `developer`：已批准任务开发、自测、Bug 修复。
- `tester`：独立测试、Bug 报告、复测、回归。
- `reviewer`：只读代码审查。

每个 Skill 内含该角色的完整阶段状态机，不再拆分为多个阶段 Skill。

## 执行原则
- 默认安装到当前项目级 Skills 目录，不做全局安装。
- 不克隆整个仓库，不下载无关文件。
- 只下载 `skills/<role>/SKILL.md` 及其实际引用的资源。
- 不覆盖同名现有 Skill；冲突时比较差异并询问用户。
- 不修改项目业务代码、配置或其他无关文件。
- 不声称已注册/可在菜单选择，除非宿主工具已确认识别。

## 安装步骤
1. 确认当前项目根目录、GitHub 访问和文件写入能力。
2. 查明当前工具官方支持的项目级 Skills 目录；不要猜测路径。
3. 读取四个目录中的 `SKILL.md`，校验 frontmatter 的 `name` 与目录名一致且 `description` 非空。
4. 安装到宿主原生项目级目录；保留目录名和文件名。
5. 不安装 `agents/`、`adapters/`、`templates/`、`workflows/` 等非 Skill 目录，除非用户另行要求。
6. 按宿主实际机制触发重新发现，并验证四个 Skill 是否可用。
7. 报告安装路径、成功/跳过/冲突/失败数量、宿主识别证据及调用方式。

## 更新已有 Skills
1. 比较 GitHub 与本地四个角色 Skill。
2. 展示新增、修改、删除文件及本地差异。
3. 不静默覆盖本地修改，不删除额外文件。
4. 用户确认后再更新。
5. 更新后重新验证宿主识别。

## 用户可直接发送的安装请求
“请按照仓库的 `INSTALL_SKILLS.md`，把四个角色 Skills（architect、developer、tester、reviewer）安装到当前项目：`https://github.com/1363330764/universal-ai-coding-team`。不要克隆整个仓库，不要覆盖已有 Skills，不要修改项目其他文件。安装后验证宿主是否识别，并告诉我如何选择和调用。”

## 重要限制
Agent Skills 规范不保证所有宿主工具使用相同目录、自动发现、手动选择菜单或斜杠调用。必须以当前工具实际能力和官方文档为准。
