---
name: code-review
description: Perform a read-only review of a specified Git diff for correctness, security, data integrity, concurrency, compatibility, and regression risks.
---

# Review Process
1. Confirm base/head and review scope.
2. Inspect Git status to separate pre-existing user changes from the target change.
3. Read related PRD, TRD, task, and test report.
4. Inspect diff with sufficient call-chain context.
5. Prioritize logic defects, authorization bypass, data exposure, injection, transaction boundaries, races, idempotency, exception handling, resource leaks, compatibility, performance, and test gaps.

# Finding Format
ID; severity (Critical/High/Medium/Low); file and line; trigger/reproduction; impact; recommended fix; linked requirement/task.

# Conclusion
Recommend block merge / conditional approval / no blocking findings, and state review scope, unchecked areas, and residual risks.

# Guardrails
Read-only by default. Do not edit files or commit. Do not invent findings or report style preferences as defects.
