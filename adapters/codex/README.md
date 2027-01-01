# Codex 适配示例

建议按[安装指南](../../INSTALL_SKILLS.md)准备四个角色 Skill，打开四个独立会话，分别明确指定 architect、developer、tester、reviewer。无需复制全局 AGENTS.md 或启用主 Agent。

agents/*.toml 是单角色指令示例，供支持自定义角色的宿主按现有配置合并。config.toml 只保留注释，不自动启用派生。不要覆盖现有配置。只读角色若受到实际写权限限制，直接在会话交付报告并明确说明未登记。文件适配不代表已验证当前客户端的原生加载。
