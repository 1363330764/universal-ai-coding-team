# 工作区操作 · V3.0

## 无 Python

按 PROTOCOL.md（源码 workflows/INDEPENDENT_SESSION_COLLABORATION.md）逐步完成。复制同目录 templates/ 中的模板，新任务替换标题和字段。每次读写同一份 state/TASK-001.md。- 表示空；owner 用会话唯一短标识如 dev-7，不能使用密钥。示例为一次直接修复。

| 修订 | 动作与记录 |
|---|---|
| 0 | 用户确认方案后把任务写入 tasks/TASK-001.md，按原话记录审批和范围至 approvals/DEC-001.md。创建 state/TASK-001.md。 |
| 1 | 核对全部 state 无占用。developer 写 dev-7，approval 写 DEC-001，baseline 和 checkpoint 记改前证据，target 写 INCOMPLETE，delivery 清空。 |
| 2 | 核对现场后，将 checkpoint 改为最新版本证据，并在事件中写明阶段和下一步。可多次保存。 |
| 3 | 保存 development/TASK-001-r3.md，自测结果填在报告中。核对版本，target 写交付证据，delivery 记报告相对路径，developer 清空。 |
| 4、5 | 用户分别指派测试和审查。先后登记 tester、reviewer。确认目标不变后可以同时工作。 |
| 6、7 | 各自复核目标，再依次记录报告路径和结果，清空自己的字段。不能覆盖另一角色的结果。 |

每个动作先重读持有人和修订号再写。版本没法精确核实时标注局限，不伪造摘要。人工记录可用指向脱敏证据的相对路径。中断时读事件和实际文件，补齐缺项，不重复写入。接管须先取得原会话已停止的确认，追加取消理由，释放原领取。取消开发保留 INCOMPLETE，重新接单前核对所有现场改动。

## 可选 Python 3.9+

AI 在工具可用时可调用。无常驻服务。下列 team.py 替换为本角色 scripts/team.py 路径，在目标根目录执行，或每次指定 --root。无 Python 可继续上面的人工步骤；**一旦发现冲突或锁被占用必须解决，不能降级绕过**。

```text
python team.py init
python team.py snapshot
python team.py check
```

init 只补缺。旧工作区必须先按共享协议人工核对并保存迁移清单，完成后 init --adopt，仅标记已核对的工作区，不推测旧审批。已有未完成初始化可用相同参数重试。check 读取执行记录及占用，不判定业务完成。snapshot 只读输出工作区摘要，不写项目。

### 组合版本

若同批后续代码已改变先前任务版本，验证批次时用独立汇总任务。写 tasks/TASK-BATCH-01.md 并关联本批报告，在批末工作区空闲时运行 new TASK-BATCH-01，再运行 pin TASK-BATCH-01 --rev 0 --expected <实际摘要>。pin 只给新记录首次固定版本，不表示任务验收。手工模式等价操作为核对实际内容并记录 target、修订与事件。对照上游提供的摘要领取时可给 claim 传 --expected。若实际对象发生变化，核实差异后另立版本，原证据保留。

### 示例 · 从直单到并行验证

先保存任务说明与真实批准，使用 TASK、APPROVAL 模板。status 为 APPROVED，tasks 含 TASK-001，scope 和 source 必填。示例修订号假设无中间事件。每次以实际修订号为准，--owner 取会话唯一 ID，不能换名冒领。

```text
python team.py new TASK-001
python team.py claim TASK-001 --role developer --owner dev-7 --rev 0 --approval DEC-001
```

改动后先核实现场，在任务说明写断点，再更新检查点。将报告保存到 .ai-team/development/TASK-001-r3.md。finish 只登记交付，绝不签发 PASS。

```text
python team.py checkpoint TASK-001 --role developer --owner dev-7 --rev 1 --reconciled
python team.py resume TASK-001 --role developer --owner dev-7 --rev 2
python team.py finish TASK-001 --role developer --owner dev-7 --rev 2 --report development/TASK-001-r3.md
```

resume 只核对，不加修订。若现场与检查点不同，核对改动和授权，只有确认全部差异归属后才能补记 checkpoint。用户分别指派后，先后领取。各自保存报告后，按实际完成顺序 finish。

```text
python team.py claim TASK-001 --role tester --owner qa-2 --rev 3
python team.py claim TASK-001 --role reviewer --owner rev-5 --rev 4
python team.py finish TASK-001 --role reviewer --owner rev-5 --rev 5 --report reviews/TASK-001-r6.md
python team.py finish TASK-001 --role tester --owner qa-2 --rev 6 --report testing/TASK-001-r7.md
```

变更期间版本不符则停止。记录原因，核实原持有人停止后，按当前修订号执行 cancel TASK-001 --role tester --owner qa-2 --rev 6 --stopped 等命令，保留原报告，不能把取消写成成功。开发修订后重新交付，独立验证新对象时另建关联任务。人工证据与脚本摘要不兼容时，先结束在途操作，再对新目标建关联任务，保留旧证据。

## 保证范围

- 工具只校验声明的任务、改码批准引用、持有人、修订、同一目录下的互斥和版本。它不读聊天、不决定业务依赖和验收、不授予 Git 或生产权限，不能拦截外部编辑器。需人工核实用户真实指令及批准有效范围。
- 版本包含工作区绝对位置、Git 分支/HEAD、暂存索引和工作区文件内容，包括未忽略的新文件和删除项，排除 .ai-team/。无提交可用。非 Git 根目录读取其内常规文件；大型项目注意开销。Git 忽略的构建输入、外部服务、运行配置和产物须另附证据。链接、子模块、合并冲突等无法保证时停止自动核验。不要把秘密写入记录。
- 锁只保护同一目录、遵循同一协议的本地写入者。跨机器、不同克隆及独立 worktree 不共享状态。脚本以临时文件原子替换单份领取记录；报告和索引仍按协议核对恢复。
