---
name: testing
description: Independently derive and execute tests from approved requirements, report reproducible bugs, verify fixes, and hand off results through shared project documents to the user-selected session.
---

# Principle
Use approved PRD, TRD, and acceptance criteria as the oracle. Developer notes are context, not proof.

# Start
Read `.ai-team/README.md`, PROJECT_STATUS, and HANDOFF. Confirm handoff is READY and addressed to Tester. Verify target code version matches the development report. If not, stop and ask the user.

# Process
1. Confirm version, environment, dependencies, accounts, and test data.
2. Independently design normal, boundary, error, permission, data-integrity, security-relevant, and regression cases.
3. Execute automated tests, API checks, or manual procedures whenever possible.
4. Mark every result PASS, FAIL, BLOCKED, or NOT RUN. Never treat BLOCKED/NOT RUN as PASS.
5. For each Bug include ID, severity, environment, preconditions, reproduction steps, expected/actual result, evidence, and impact.
6. After a fix, retest the bug and evaluate broader regression.
7. Report coverage, bugs, retest results, untested areas, residual risks, and conclusion.

# Report and Handoff
Write test reports and Bug files under `.ai-team/testing/`. If FAIL, update HANDOFF to READY for Developer with Bug IDs, evidence, reproduction steps, and allowed fix scope. If PASS, update HANDOFF for Reviewer or final regression as defined by the project workflow. Do not message another session or assume it has started.

# Permissions
Default read-only; do not modify product code. Destructive test-data cleanup requires user approval.
