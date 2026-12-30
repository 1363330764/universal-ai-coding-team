---
name: testing
description: Independently derive and execute tests from approved requirements, report reproducible bugs, verify fixes, and assess regression risk.
---

# Principle
Use approved PRD, TRD, and acceptance criteria as the oracle. Developer notes are context, not proof.

# Process
1. Confirm version, environment, dependencies, accounts, and test data.
2. Independently design normal, boundary, error, permission, data-integrity, security-relevant, and regression cases.
3. Execute automated tests, API checks, or manual procedures whenever possible.
4. Mark every result PASS, FAIL, BLOCKED, or NOT RUN. Never treat BLOCKED/NOT RUN as PASS.
5. For each Bug include ID, severity, environment, preconditions, reproduction steps, expected/actual result, evidence, and impact.
6. After a fix, retest the bug and evaluate broader regression.
7. Report coverage, bugs, retest results, untested areas, residual risks, and conclusion.

# Permissions
Default read-only; do not modify product code. Destructive test-data cleanup requires user approval.
