# Universal AI Coding Team · V3.0

四个长期会话分别担任架构师、开发、测试和审查。用户直接给目标会话下指令，各会话用同一个项目的 `.ai-team/` 交接。Markdown 即可运行，可选 Python 工具核对版本、领取和恢复。无需后台服务或主 Agent。

## 让 Agent 自动安装（复制使用）

将下面整段复制到目标项目的 AI 编程会话中。

```text
请帮我把 Universal AI Coding Team 的四个角色 Skills 安装到当前项目。
仓库 https://github.com/1363330764/universal-ai-coding-team

请先读取仓库的 INSTALL_SKILLS.md，核实当前 AI 编程工具支持的项目级 Skills 目录，再按指南安装 architect、developer、tester、reviewer。固定同一个版本或提交，安装每个角色所需的 SKILL.md、共享协议、模板和辅助脚本。可以按文件获取，无需克隆整个仓库。

安装前检查已有同名文件，保留用户修改。遇到冲突先列出差异并询问我，未经确认不要覆盖。不要修改业务代码、项目配置或全局设置，不要提交或推送 Git。

安装后检查文件完整性，验证宿主是否识别四个角色。告诉我安装路径、成功或跳过的角色、冲突和未验证事项，并给出四个会话的调用示例。若宿主不支持原生 Skills，请说明如何显式引用对应 SKILL.md。
```

## 手动安装

在目标项目根目录运行任意一种安装方式，路径替换为本工具仓库实际位置。默认目标为 `.agents/skills`，先按宿主支持的目录调整。也可将离线包内四个角色目录整体复制到项目的技能目录。

```powershell
& 'D:\tools\universal-ai-coding-team\scripts\install.ps1'
```
```bash
bash /path/to/universal-ai-coding-team/scripts/install.sh
```

[安装、离线使用与升级](INSTALL_SKILLS.md) · [给 AI 的入口](AGENT_ENTRY.md) · [使用示例](docs/EXAMPLES.md) · [工具与手工记录](docs/TOOLING.md)

新建四个独立会话，分别声明角色。每次只使用本角色的 Skill。按任务选起点，可直接使用下列指令。

| 会话 | 第一句话示例 |
|---|---|
| [Architect](skills/architect/SKILL.md) | 你是架构师。为现有系统增加用户导出功能，先查项目，再和我确认需求。 |
| [Developer](skills/developer/SKILL.md) | 你是开发。按状态筛选后总数不对，先调查，等我确认方案再改。 |
| [Tester](skills/tester/SKILL.md) | 你是测试。验证刚交付的分页修复，重点检查空结果和权限范围。 |
| [Reviewer](skills/reviewer/SKILL.md) | 你是审查。检查当前工作区的导出权限改动，指出触发条件和影响。 |

## 两条日常路径

**小修复**　开发先调查并提出范围、分支建议和验证方案。用户确认后开发与自测。不要求先补整套 PRD、TRD。完成后开发给出理由，用户选择直接验收、测试、审查或两者。

**新功能**　架构师先调查并澄清。第一次审批需求和验收标准，第二次审批完整技术方案与全部批次。架构师交付后待命。开发在指定批次内按依赖连续工作，每批结束停下。用户决定是否进入下一批。

**交接**　直接切换目标会话下指令。不用回上游回复，不靠其他会话的聊天记录。任务不唯一时再选。用户验收不包含提交、推送、合并或部署。

**返工**　确认的代码缺陷交开发修复，原角色复测或复审。用户明确要求暂缓时保留为未解决的遗留问题，其他无关任务可以继续。

**有限并行**　测试与审查可针对同一固定版本并行，各写报告。公共状态串行登记。验证期间不改码、不切分支。独立新需求可另行分析。角色约定不能提供操作系统级权限隔离。

## 维护与验证

- [全流程及责任](workflows/DEVELOPMENT_WORKFLOW.md) · [共享协议](workflows/INDEPENDENT_SESSION_COLLABORATION.md) · [状态转换](docs/ROLE_SKILL_STATE_MACHINE.md)
- [模板](templates/) · [工具适配](adapters/README.md) · [版本变化](CHANGELOG.md) · [发布检查](docs/RELEASE_CHECKLIST.md)
- 开发者在本仓库运行 `python scripts/validate.py` 和 `python -B -m unittest discover -s tests -v`。测试只操作临时项目，不向远端发送内容。
