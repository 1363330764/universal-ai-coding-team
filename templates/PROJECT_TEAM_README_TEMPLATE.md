# Project AI Team Workspace

This folder is the shared source of truth for independent AI role sessions.

## Model
Architect, Developer, Tester, and Reviewer are separate sessions. There is no supervisor Agent and no agent-to-agent messaging. The user switches sessions and approves stage gates.

## Before working
Read PROJECT_STATUS.md and HANDOFF.md, then read all referenced inputs. Work only if HANDOFF is READY and addressed to your role. If missing or conflicting, stop and ask the user.

## Documents
- PROJECT_STATUS.md: current project state
- HANDOFF.md: current authorized handoff
- DECISIONS.md: user-confirmed decisions
- requirements/: PRD
- architecture/: project analysis and TRD
- tasks/: task plan and task specifications
- development/: developer reports
- testing/: test reports and bugs
- reviews/: code review reports

## Rules
Do not message or invoke other sessions. Complete your role's work, write its report, update HANDOFF and PROJECT_STATUS, and tell the user which session to open next. Only one session edits shared status files at a time.
