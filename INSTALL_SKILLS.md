# 安装与升级 · V3.0

## 给 AI 的安装请求

> 请从我指定的 Universal AI Coding Team 版本按 INSTALL_SKILLS.md 安装四个项目级角色。先确定本工具的项目 Skill 目录或使用我指定的目录。只安装所需资源，不覆盖已有文件，不修改业务配置。说明实际写入路径、冲突及宿主识别证据。

## 离线安装

成品离线包内是四个角色目录。将它们完整复制到目标技能目录，遇同名先比较。源码仓库的 skills/ 仅存角色正文，公共资源在仓库中只维护一份。不能只复制源码中的四个 SKILL.md。

在目标项目根目录执行下列一种方式。例中目标为 .agents/skills，其他宿主显式指定目标目录。

```powershell
& 'D:\tools\universal-ai-coding-team\scripts\install.ps1' -Target '.agents/skills'
```

```bash
bash /path/to/universal-ai-coding-team/scripts/install.sh --target .agents/skills
```

仅安装开发角色可加 -Skill developer 或 --skill developer。Windows 若策略限制执行本地脚本，直接复制离线包。脚本无需 Python，不写全局配置，也不自动初始化 .ai-team/。

## 远程按文件安装

固定同一个已核实的 tag 或 commit。每个角色 R 分别取以下文件。安装前检查角色名、版本及已有文件，任一读取失败时不要宣称完整安装。

| 仓库来源 | 安装到技能目录下 |
|---|---|
| skills/R/SKILL.md | R/SKILL.md |
| workflows/INDEPENDENT_SESSION_COLLABORATION.md | R/references/PROTOCOL.md |
| docs/TOOLING.md | R/references/TOOLING.md |
| templates/ 下所有 *_TEMPLATE.md | R/references/templates/ 同名文件 |
| scripts/team.py | R/scripts/team.py |

R 取 architect、developer、tester、reviewer。先复制依赖，最后放 SKILL.md。仅在核实脚本来源和内容后才运行。不得为安装自动复制 AGENTS.md、注册主 Agent、改动 .gitignore 或提交文件。无法写入或运行脚本的宿主可以按协议手工读取角色文档。

## 验证

- 对照上表逐文件核验。源码包可运行 python scripts/validate.py --installed <技能目录> 静态比对。
- 在四个独立会话分别选择对应角色，按[示例](docs/EXAMPLES.md)试读。只要尚未在宿主中观察到角色被识别，就报告“文件已安装，宿主识别未验证”。
- 测试只读审查不应先创建文件。需要持久交接时，确认项目允许后按共享协议初始化。无 Python 用模板即可。

## 从旧版升级

默认跳过已存在的角色。先在临时目录安装新版，比较差异并备份旧文件。用户明确同意后才可用 -Force 或 --force 更新同名受管文件，额外文件保留。本地改过的同名文件需先合并，强制更新会替换该文件。中断后比较全部资源，再补缺，避免混用不同协议。

保留旧七个 Skill 和其他自定义资源，用户决定是否停用。先完成旧会话交接盘点，再按[共享协议](workflows/INDEPENDENT_SESSION_COLLABORATION.md)导入进行中的任务、决定和报告。未核实的旧批准不能复用。V3 不删除旧文件。详见[版本说明](docs/VERSIONING.md)。
