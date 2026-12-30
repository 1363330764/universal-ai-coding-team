---
name: requirement-analysis
description: Clarify rough software requirements, identify missing or conflicting business rules, ask focused questions, and create a PRD only after user confirmation; record handoff for the next independent session.
---

# Goal
Turn a user's natural-language idea into clear, buildable, testable requirements. The user does not need to know every detail upfront.

# Process
1. Restate the business goal, user roles, and use cases.
2. Identify missing information around permissions, data scope, workflow/state transitions, validation, boundaries, failures, audit, privacy, security, performance, compatibility, and acceptance.
3. Ask focused questions grouped by topic. Prioritize questions that change business flow, permissions, data model, or external contracts.
4. Offer recommendations and explain trade-offs, but let the user decide business rules.
5. Classify decisions as CONFIRMED, OPEN, OUT_OF_SCOPE, or ASSUMPTION. Assumptions must be explicitly confirmed.
6. Detect contradictions, duplicate requirements, and vague/non-verifiable language.
7. Present a concise requirement summary and unresolved questions.
8. Generate PRD only after the user confirms the requirement baseline.

# PRD Sections
Background and goals; roles and permissions; in-scope features; out-of-scope items; core workflows; numbered functional requirements; data/state rules; edge/error cases; non-functional requirements; measurable acceptance criteria; confirmed decisions; open questions.

# Handoff
Write the PRD under `.ai-team/requirements/PRD.md`. After user approval, update `.ai-team/PROJECT_STATUS.md` and `.ai-team/HANDOFF.md` with the next Architect activity (project analysis/TRD), required inputs, and approval reference. Do not message another session; stop and let the user switch sessions when ready.

# Guardrails
Do not write product code. Do not invent business rules. Do not present assumptions as facts. If critical roles, workflows, permissions, or acceptance criteria remain unresolved, label the PRD as a draft.
