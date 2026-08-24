# Coverage and prioritization model

Use this model internally before the first round and after each reply. Do not turn it into a questionnaire or show the raw score unless the user asks.

## Coverage dimensions

Mark each relevant dimension `clear`, `partial`, or `missing`. Ignore dimensions that cannot affect the requested delivery.

| Dimension | Decisions to inspect |
|---|---|
| User and outcome | Primary user, problem, desired result, success signal |
| Scope | First release, future scope, explicit exclusions, ownership boundary |
| Workflow and states | Entry point, happy path, state transitions, empty/error/recovery paths |
| Data | Inputs, outputs, source of truth, identity, retention, deletion, sensitivity |
| Permissions and safety | Roles, authentication, authorization, consent, abuse and compliance limits |
| Interfaces | Delivery surface, accessibility, localization, notifications, human approval points |
| Integrations | External systems, connection state, quotas, versions, refresh, failure behavior |
| Quality attributes | Performance, reliability, scale, observability, portability, maintainability |
| Acceptance | Testable scenarios, measurable thresholds, Definition of Done |
| Constraints and risks | Budget, deadline, technology, dependencies, rejected alternatives, open risks |

## Priority score

For each partial or missing decision, estimate:

- `impact`: 1 low, 2 medium, 3 high. Would the answer change delivery, architecture, safety, or acceptance?
- `uncertainty`: 1 mostly implied, 2 multiple plausible answers, 3 unknown or conflicting.
- `priority = impact x uncertainty`.

Ask score 6-9 questions first. Ask score 3-4 questions only if they are needed to close the delivery boundary. Record score 1-2 items as assumptions or defer them; do not consume a round with them.

## Question construction

- A batch should resolve one decision area, not exhaust every dimension.
- Prefer one question that separates materially different paths over several preference questions.
- Options must describe distinct outcomes. Say `可多选` when combinations are valid.
- Explain the stake in one sentence for high-impact decisions.
- Recommend an option only when evidence supports it; distinguish the recommendation from the user's decision.
- Convert vague qualities into a measurable threshold only when the threshold changes acceptance.

## Adaptive stopping

Stop the planned rounds early when:

- all high-impact dimensions are clear;
- remaining items can be declared as non-blocking assumptions or risks;
- included scope, excluded scope, and acceptance criteria are testable.

Extend the estimate only when a reply introduces a new user group, delivery surface, data boundary, integration, compliance constraint, or contradiction. Explain the reason before changing `共 y 轮`.

## Conflict handling

When a new answer conflicts with the decision ledger:

1. Quote the two incompatible decisions briefly.
2. Explain what downstream behavior differs.
3. Ask one reconciliation question with mutually exclusive options.
4. Replace the superseded decision after the user answers; do not keep both as confirmed.

Do not infer that the latest answer wins when the conflict may be accidental.
