# Codex Adapter

This adapter contains the native Codex agent configuration generated from the universal role definitions.

## Install

Copy these files into the target project:

- `config.toml` → `.codex/config.toml`
- `agents/*.toml` → `.codex/agents/*.toml`
- `../../skills/` → `.agents/skills/` (or run the universal installer)
- `../../AGENTS.md` → project root

If files already exist, merge carefully rather than overwriting. Codex agents inherit the parent session's permissions; role instructions are not a security sandbox.
