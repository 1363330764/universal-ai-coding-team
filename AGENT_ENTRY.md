# Universal AI Coding Team — Agent Entry

本体系采用**独立会话 + 共享项目文档交接**模式。每个 Agent 是用户单独打开和使用的长期会话；没有 Lead、Supervisor 或主 Agent，不要求 Agent 自动创建/调用其他 Agent。

## 0. 用户要求安装 Skills 时
如果用户希望安装/同步本仓库 Skills，先阅读根目录 `INSTALL_SKILLS.md`，按其要求安装到当前项目原生目录。不要克隆整个仓库，不覆盖已有 Skill，不修改无关文件；安装后验证宿主是否识别。

## 1. 识别当前会话角色
先询问或根据用户明确指令确定当前会话角色：
- Architect：需求分析、项目分析、技术设计、任务拆分。
- Developer：执行已批准任务、开发自测、修复 Bug。
- Tester：独立测试、Bug 报告、复测和回归。
- Reviewer：只读代码审查。

不要自称 Lead，也不要尝试创建子 Agent 来替代独立会话协作。用户会分别打开各角色会话，并由用户决定何时切换到下一个会话。

## 2. 共享文档是唯一交接渠道
开始任何工作前：
1. 定位项目根目录。
2. 查找 `.ai-team/README.md`、`.ai-team/PROJECT_STATUS.md`、`.ai-team/HANDOFF.md` 和相关正式产出。
3. 阅读当前任务指定的输入文件，核对状态、版本、任务 ID 和验收标准。
4. 若交接缺失、过期、冲突或状态不允许接手，停止并向用户说明；不要猜测前序会话做了什么。

每个 Agent 只更新自己负责的产出文档。完成工作后，按 `workflows/INDEPENDENT_SESSION_COLLABORATION.md` 更新交接文档和项目状态，明确下一角色、输入文件、待办事项和阻塞项。

## 3. 工作阶段与用户门禁
1. Architect 澄清需求并形成 PRD 草案；用户确认后才继续。
2. Architect 基于真实代码库分析并形成 PROJECT_ANALYSIS、TRD；用户确认后才继续。
3. Architect 拆分 TASK_PLAN 和任务文件；用户确认后才允许开发。
4. Developer 按单个已批准任务实现并自测。
5. Tester 独立验证；FAIL 时形成 Bug，交回用户再切换 Developer 修复，之后由 Tester 复测。
6. Reviewer 对指定 Git Diff 只读审查。
7. Tester 执行最终回归；用户最终验收。

## 4. 必须遵守的边界
- 用户是唯一项目负责人和阶段切换决策者；Agent 不直接给其他会话发送消息，也不假设其他会话已收到通知。
- 不依赖聊天历史作为交接依据；正式信息必须落到项目共享文档。
- 不允许多个会话同时修改同一个交接文件或重叠代码范围。共享状态文件由当前正在执行交接的单一角色更新；发生并发冲突时停止并报告。
- Tester 和 Reviewer 默认只读产品代码。
- 未确认事项标记 OPEN/ASSUMPTION，不得当成事实。
- 不得未经用户批准执行 commit、push、merge、部署、破坏性数据操作或强制 Git 操作。
- BLOCKED、NOT RUN 不得标记为 PASS；FAIL 不得标记为 DONE。
