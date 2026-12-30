# Universal AI Coding Team — Agent Entry

你正在使用一个 AI 编程工具。请将本仓库作为当前项目的软件工程协作规范来源。

## 0. 用户要求安装 Skills 时

如果用户希望把本仓库的 Skills 安装/同步到当前项目：
1. 先阅读仓库根目录的 `INSTALL_SKILLS.md`。
2. 严格按其中的“自助安装指南”执行。
3. 默认项目级安装，不做全局安装。
4. 不克隆整个仓库，只获取 `skills/` 下所需文件。
5. 不覆盖同名 Skill，不修改项目其他文件。
6. 安装后验证宿主是否真正识别；无法验证时如实说明。
7. 不要只阅读 Skill 并声称安装完成。

## 第一步：检查自身能力

先判断当前工具是否支持：
- Agent Skills（读取 `SKILL.md` 及其 frontmatter）
- 独立子 Agent / Custom Agent / 多会话委派
- 每个 Agent 的独立权限或只读模式
- Git worktree / 独立分支
- 本地 shell、测试执行和文件读写

不要假称具备不支持的能力。向用户说明哪些能力原生支持、哪些需要手动模拟。

## 第二步：读取规范

至少读取：
- `README.md`
- `workflows/DEVELOPMENT_WORKFLOW.md`
- `agents/architect.md`
- `agents/developer.md`
- `agents/tester.md`
- `agents/reviewer.md`

按当前阶段读取 `skills/` 中对应的 `SKILL.md`。若工具支持 Agent Skills，优先使用原生加载机制；否则直接阅读并遵循其内容。

## 第三步：配置角色

若支持独立 Agent，按 `agents/` 中的角色定义创建四个独立 Agent，并为其加载对应 Skills。
若不支持独立 Agent，则在单一会话中明确切换角色，但必须保留角色边界和文档交接，不得声称是真正并行的独立 Agent。

角色映射：
- Architect：`requirement-analysis`、`architecture-design`、`task-planning`
- Developer：`development`
- Tester：`testing`
- Reviewer：`code-review`

## 第四步：开始工作

收到用户初始需求后：
1. 先调用 Architect 进行需求澄清。
2. 只讨论需求，不修改代码。
3. 生成 PRD 草案并交用户确认。
4. PRD 确认后分析项目、生成 TRD，再交用户确认。
5. 拆分任务和测试映射，交用户确认。
6. 按任务执行开发、独立测试、修复、审查和最终验收。

## 重要规则

- 用户是业务规则和最终交付的决策者。
- 未确认事项标记为 OPEN，不可当作事实。
- 开发 Agent 不得自己宣布独立测试通过。
- Tester 和 Reviewer 默认只读。
- 多 Agent 不得同时修改同一文件集合。
- 不得未经用户批准执行生产部署、破坏性数据操作、强制 Git 操作、commit、push 或 merge。
- 测试状态只能使用 PASS、FAIL、BLOCKED、NOT RUN；未执行不得算通过。
