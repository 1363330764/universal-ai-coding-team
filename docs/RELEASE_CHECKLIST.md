# Release Checklist

- [ ] Run `python scripts/validate.py`.
- [ ] Verify every Skill has valid `name` and `description` frontmatter.
- [ ] Verify all agent role definitions agree with the workflow.
- [ ] Test install.sh on a clean temporary target.
- [ ] Test install.ps1 on Windows PowerShell.
- [ ] Check no credentials, tokens, private URLs, or user data are included.
- [ ] Update CHANGELOG.md.
- [ ] Review tool adapter documentation against current official docs.
- [ ] Tag release using `vMAJOR.MINOR.PATCH`.
