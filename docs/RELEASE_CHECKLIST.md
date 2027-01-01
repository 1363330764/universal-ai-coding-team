# 发布前检查

- [ ] python scripts/validate.py 和 python -B -m unittest discover -s tests -v
- [ ] Bash 与 PowerShell 在空目录、已有本地文件、路径含空格时验证
- [ ] 按 INSTALL_SKILLS.md 生成离线目录后用 --installed 比对
- [ ] 检查无 Python 路径和旧状态恢复，注明实测与未测环境
- [ ] 不打包 .git、缓存、.ai-team、凭据、用户数据与测试临时目录
- [ ] 版本说明、迁移、角色与适配器一致
- [ ] 分别获得需要的提交、推送、打 tag、发布授权
