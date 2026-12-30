# Tool Adapters

The core `skills/`, `agents/`, `workflows/`, and `templates/` directories are vendor-neutral.

Use the native adapter when one exists. If it does not, read `AGENT_ENTRY.md` and follow the generic fallback.

## Current native adapter
- `codex/`: native Codex multi-agent TOML configuration.

## Other tools
For Claude Code, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Windsurf, and other tools:
1. Install the common Skills if the tool supports Agent Skills.
2. Read `AGENT_ENTRY.md`.
3. Map role definitions from `agents/` to the host's own custom-agent format if supported.
4. If the host has no independent subagents, use the generic sequential-role fallback.
5. Check the target tool's current official documentation before installing tool-specific config; do not copy another tool's config format blindly.

Contributions adding adapters should include supported tool/version, exact install paths, role invocation examples, permissions, isolation behavior, and known limitations.
