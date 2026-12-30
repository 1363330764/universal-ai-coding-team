# Tool Compatibility and Adapter Policy

This repository's core is tool-neutral. Do not claim universal runtime compatibility.

## Capability levels

- Level 1 — Readable: tool can read Markdown files and follow instructions.
- Level 2 — Skills-native: tool supports Agent Skills (`SKILL.md`) and can load skills.
- Level 3 — Multi-agent: tool can create independent subagents/custom agents.
- Level 4 — Isolated execution: tool supports separate worktrees/branches, permissions, or sandboxes.

A tool may support some levels and not others.

## Adapter policy

Keep vendor-specific files under `adapters/<tool>/`. Do not put vendor-specific frontmatter, paths, or invocation syntax into the core Skill content unless required by the Agent Skills specification.

Each adapter should document:
1. Supported tool/version.
2. Skill discovery/install path.
3. Agent registration format.
4. How to invoke each role.
5. Permission/read-only behavior.
6. Parallel execution and workspace isolation.
7. Known limitations and manual fallback.

## Generic fallback

If the host cannot register agents:
- Read the relevant `agents/*.md`.
- Load the relevant `skills/*/SKILL.md` as working instructions.
- Switch roles sequentially in separate conversations where possible.
- Use project documents as the source of truth.
- Do not claim true independent agents or permission isolation.
