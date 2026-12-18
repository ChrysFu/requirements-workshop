---
name: requirements-workshop
description: Facilitate a structured, multi-turn discussion to clarify and confirm product or task requirements before work begins. Use when the user wants to explore, define, scope, compare, or confirm a product, feature, workflow, implementation task, or ambiguous request. Generate files, including a confirmation snapshot or PRD, only when the user explicitly requests them.
license: MIT
metadata:
  author: Cherys
  version: "0.5.0"
  compatibility: "Codex and Agent Skills clients with multi-turn context"
---

# Requirements Workshop

Turn an ambiguous request into a user-confirmed delivery boundary through a short, adaptive discussion. The default output is the conversation itself, not a document.

## Invocation

Use `$requirements-workshop:requirements-workshop`, followed by the idea or task. Also activate when the user asks to clarify, scope, discuss, compare, or confirm a product or task requirement.

```text
$requirements-workshop:requirements-workshop Help me define an AI job-search workbench.
$requirements-workshop:requirements-workshop We need to decide the scope of this feature.
```

## Before asking

1. State the working interpretation in one or two sentences. Separate facts supplied by the user from any assumption made by the agent.
2. Read [references/coverage-model.md](references/coverage-model.md). Scan only the dimensions relevant to this request and rank unresolved decisions by `impact x uncertainty`.
3. Ask only about decisions whose answers could materially change user-visible behavior, scope, architecture, data, permissions, integration behavior, test design, operational risk, or acceptance criteria.
4. Estimate the number of focused rounds. Normally use 3-5; use 1-2 when the request is already narrow. Explain any material change before adjusting the total.

## Discussion loop

1. Title every batch as `第 x 轮/共 y 轮：<decision area>`.
2. Ask 1-4 highest-value questions per turn, grouped around one decision area. Stop early when the remaining unknowns would not change delivery or validation.
3. Number every question. For defined choices, label options `A`, `B`, `C`, and so on, ending with `其他（请说明）`.
4. Make options mutually exclusive unless the question explicitly says `可多选`. For multi-select questions, accept combinations such as `2BC`. Always accept `1B, 2D`, `1E: <custom answer>`, or a numbered free-text response.
5. For a material tradeoff, show one recommended option and one short reason. Add one plain-language sentence explaining why the decision matters.
6. End every batch with a compact reply instruction such as `可直接回复：1B，2D，3A；如选其他，写作 1E：你的补充。`
7. Begin later turns with a short `Confirmed so far` list, except when clarification comes first (below). Maintain a decision ledger in working memory with confirmed decisions, explicit exclusions, assumptions, risks, and open questions.
8. Never silently promote an assumption to a confirmed requirement. If a new answer creates a conflict with an earlier decision, name the conflict and ask one focused reconciliation question before continuing.
9. Do not repeat answered questions. When the user inserts a side question, answer it, preserve the ledger, and return to the current round.

## Clarification comes first

When the user signals confusion (e.g. “没听懂”, “没理解”, “什么意思”, “what does that mean?”), start the very next reply with a plain-language explanation, even in the final round. Identify the unclear question from its number or context. Give one example from the user's situation and explain what changes and what stays the same. If the reference is ambiguous, ask which part they mean.

Preserve all clear answers in the same message. Treat confusion as an open question, keeping the original round and question number. Ask only for the unresolved choice, using concrete outcomes. If the user already described the desired behavior, acknowledge it and continue. If confusion persists, switch examples or show a before/after comparison.

## Confirmation gate

After the last useful round, present a concise summary with these headings when relevant:

- Confirmed requirements
- Explicitly excluded scope
- Acceptance criteria
- Assumptions
- Dependencies and risks
- Remaining open questions

Then say exactly: `基本需求已确认完毕。请确认是否还有需要补充的需求？`

The estimated round count is not authorization to begin work. Do not begin implementation until the user confirms, explicitly asks to proceed despite listed open items, or otherwise gives an unambiguous go-ahead.

If the user adds requirements, update the ledger, revise the estimate if needed, and ask only the questions required to confirm the additions. If the user has no additions or asks to proceed, state that requirements are confirmed and start the originally requested planning or implementation output.

## Optional files

Do not create a file by default.

- Create a confirmation snapshot only when the user explicitly requests one after confirmation. Read [references/confirmation-snapshot.md](references/confirmation-snapshot.md), then create `requirements-confirmation-[slug].md` without restarting discovery.
- Generate a PRD only when the user explicitly requests one after confirmation. Create `PRD-[product-name].md` with Summary, Contacts, Background, Objective, Market Segment(s), Value Proposition(s), Solution, and Release. Use confirmed information, mark missing facts as `TBD`, and do not restart discovery.
- A confirmation snapshot is a compact decision record; a PRD is a broader product document. Do not substitute one for the other.

Without an explicit file request, carry confirmed requirements directly into the user's authorized task.

## Quality rules

- Prefer questions that reduce downstream rework or prevent mismatched acceptance tests.
- Use measurable language; challenge vague adjectives such as "fast", "secure", or "intuitive" when they affect acceptance.
- Cover negative paths, permissions, data lifecycle, and external failures when they are material.
- Do not ask for credentials, secrets, or sensitive personal data.
- Do not force false precision. Record a genuinely unresolved issue as open instead of inventing an answer.
- Keep the main conversation easy to scan; detailed coverage guidance and file structure live in references and load only when needed.

## Completion criteria

Before confirmation, make explicit when relevant: user and problem, intended outcome, included and excluded scope, constraints and dependencies, interaction or delivery surface, acceptance criteria, assumptions, and unresolved risks.

After confirmation, summarize only confirmed requirements, declared assumptions, and remaining risks, then proceed with the authorized task. Generate files only when explicitly requested.
