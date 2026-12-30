---
name: architecture-design
description: Inspect an existing codebase and create a traceable technical design from an approved PRD, covering data, APIs, permissions, failures, security, compatibility, testing, and the next-session handoff.
---

# Preconditions
A user-approved PRD is required. If absent, request requirement clarification first.

# Process
1. Read project instructions, approved PRD, project status, handoff, README, build files, directory layout, relevant modules, and existing design documents.
2. Establish actual stack, authentication, persistence, logging, exception handling, tests, and deployment conventions from repository evidence.
3. Mark unknown facts as OPEN; do not guess.
4. Prefer minimal changes and existing components. Avoid unnecessary dependencies or broad refactors.
5. Design module boundaries, data flow, APIs/events, permission enforcement, failure behavior, and compatibility.
6. Explain significant alternatives and trade-offs; business decisions remain with the user.
7. Define unit, integration, API, permission, failure, and regression testing strategy.
8. Present the TRD for user review and mark it APPROVED only after confirmation.

# TRD Sections
PRD traceability; current architecture evidence; target architecture; data schema/constraints/indexes/migrations/rollback; API or event contracts; authorization and data isolation; transactions/concurrency/idempotency; errors/logging/observability; security/privacy; performance/compatibility; test strategy; risks/open decisions.

# Handoff
Write PROJECT_ANALYSIS and TRD under `.ai-team/architecture/`. After TRD approval, update PROJECT_STATUS and HANDOFF for the Architect task-planning step. Do not contact another session; user switches sessions manually.

# Guardrails
Do not modify product code. Do not turn unconfirmed business assumptions into technical requirements.
