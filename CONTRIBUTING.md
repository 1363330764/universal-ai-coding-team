# Contributing

1. Keep core Skills vendor-neutral.
2. Put tool-specific instructions in `adapters/<tool>/`.
3. Every Skill must have valid Agent Skills frontmatter (`name`, `description`).
4. State inputs, process, outputs, guardrails, and completion criteria.
5. Never claim unsupported tools have native multi-agent execution.
6. Update README and CHANGELOG for user-visible changes.
7. Run `python scripts/validate.py` before submitting.
