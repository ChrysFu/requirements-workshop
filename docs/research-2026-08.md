# Requirements workflow landscape review

Research snapshot: 2026-08-24. This review uses repository metadata, current default-branch files, releases, licenses, and tests from GitHub. Stars are an adoption signal only; they are not treated as proof of quality.

## Current project assessment

Requirements Workshop 0.4 already had a strong interaction contract:

- numbered, bounded rounds with compact `1B, 2D` replies;
- a running `Confirmed so far` record;
- explicit included scope, exclusions, acceptance criteria, and risks;
- a hard confirmation gate before implementation;
- PRD creation only when explicitly requested;
- a Codex marketplace package, protocol tests, and three complete examples.

The main gaps were not missing features, but missing operating discipline around them:

- no explicit coverage model for deciding which questions have the highest value;
- assumptions and contradictory answers were not first-class ledger entries;
- no portable Agent Skills metadata or generic installer;
- no optional, lightweight decision snapshot distinct from a PRD;
- examples were checked for existence but not evaluated as complete interaction protocols.

## Projects reviewed

All eight projects had default-branch activity within the 12 months ending 2026-08-24. Counts and release data below are point-in-time observations.

| Project | Recent evidence | What it does well |
|---|---|---|
| [github/spec-kit](https://github.com/github/spec-kit) | Created 2025-08-21; pushed 2026-08-21; `v1.0.1`; 131k stars; MIT | Its [clarify workflow](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md) scans a coverage taxonomy, ranks questions by impact and uncertainty, limits questions, writes accepted answers incrementally, and revalidates a requirements checklist. Its [spec template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) emphasizes independent user journeys, negative paths, and measurable outcomes. |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | Created 2025-08-05; pushed 2026-08-24; `v1.10.0`; 66k stars; MIT | Separates exploration from implementation, models planning artifacts as a dependency graph, validates before apply, and preserves an archive trail. The [explore Skill](https://github.com/Fission-AI/OpenSpec/blob/main/skills/openspec-explore/SKILL.md) stays adaptive instead of forcing a form; the [schema](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml) makes artifact dependencies explicit. |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Created 2025-04-13; pushed 2026-08-23; `v6.11.0`; 52k stars; MIT with trademark notice | Uses decision-point elicitation instead of asking everything upfront, adapts workflow depth to the task, and provides quality rubrics. Its [PRD validation checklist](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/web-bundles/prd-coach/prd-validation-checklist.md) checks decision readiness, scope honesty, done-ness, and downstream usability rather than document length. |
| [obra/superpowers](https://github.com/obra/superpowers) | Created 2025-10-09; pushed 2026-08-19; `v6.3.0`; 276k stars; MIT | Classifies work by depth, asks only the questions that matter, compares approaches with a recommendation, and treats approval as a hard gate. Its [brainstorming Skill](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) scales the artifact but never removes approval; [verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) requires fresh evidence before success claims. |
| [buildermethods/agent-os](https://github.com/buildermethods/agent-os) | Created 2025-07-16; pushed 2026-05-05; `v3.0.0`; 5.3k stars; MIT | Grounds specification work in product context, existing standards, and reference implementations. Its [shape-spec command](https://github.com/buildermethods/agent-os/blob/main/commands/agent-os/shape-spec.md) records scope, decisions, context, standards, and references so a later implementer can understand why the work was shaped that way. |
| [Pimzino/claude-code-spec-workflow](https://github.com/Pimzino/claude-code-spec-workflow) | Created 2025-07-18; pushed 2025-09-07; 3.8k stars; MIT | Uses explicit Requirements -> Design -> Tasks approval gates, validates each phase, analyzes the existing codebase first, and creates atomic tasks with requirement references. The [spec-create workflow](https://github.com/Pimzino/claude-code-spec-workflow/blob/main/.claude/commands/spec-create.md) is a clear example of downstream traceability. |
| [anthropics/skills](https://github.com/anthropics/skills) | Created 2025-09-22; pushed 2026-08-21; 171k stars; mixed per-skill licensing | Demonstrates self-contained Skills, progressive disclosure, focused references and scripts, and evaluation-driven improvement. Its [Skill creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) favors lean prompts, representative eval cases, and iteration from observed failures rather than adding untested instructions. |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Created 2025-12-16; pushed 2026-08-09; 24k stars; Apache-2.0 code / CC-BY-4.0 docs | Defines the portable `SKILL.md` format, optional license/compatibility/metadata fields, progressive disclosure, relative references, validation, and the cross-client `.agents/skills/` convention. See the [format specification](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) and [client implementation guide](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx). |

## Practices adopted in 0.5

| Adopted practice | Local implementation | Evidence source |
|---|---|---|
| Coverage scan before questioning | `references/coverage-model.md` defines relevant decision dimensions | Spec Kit |
| Prioritize material ambiguity | Candidate questions use `impact x uncertainty`; low-value unknowns become declared assumptions or risks | Spec Kit, BMAD |
| Adaptive depth without losing approval | Narrow tasks may use fewer rounds; the final user confirmation remains mandatory | Superpowers, OpenSpec |
| Explicit assumption and conflict handling | The working ledger separates decisions, exclusions, assumptions, risks, and open questions; conflicts trigger reconciliation | Spec Kit, Agent OS |
| Lightweight decision artifact | A confirmation snapshot is available only on explicit request and remains distinct from a PRD | Agent OS, OpenSpec |
| Progressive disclosure | Coverage guidance and snapshot structure live in focused `references/` files | Anthropic Skills, Agent Skills specification |
| Cross-client distribution | Standard frontmatter plus a safe installer for `.agents/skills/requirements-workshop` | Agent Skills specification |
| Executable protocol evaluation | `scripts/evaluate_examples.py` checks round numbering, cumulative confirmation, compact replies, and the final approval prompt | Anthropic Skills eval guidance, Spec Kit validation |

## Practices deliberately not adopted

- Requirements Workshop does not force Requirements -> Design -> Tasks artifacts. Its job ends at a confirmed boundary and returns to the user's original task.
- It does not write accepted answers to disk after every round. Conversation-first behavior protects the user's preference that files are opt-in.
- It does not require one question per message. Small themed batches preserve the established compact `1B, 2D` reply experience.
- It does not require a Node.js or Python package dependency. The new installer and evaluator use the Python standard library because no external runtime adds enough value here.
- It does not copy external prompts, templates, or code. The implementation translates observed principles into the existing project protocol.

## Evaluation limits

This is a repository-level comparative review, not a controlled benchmark. Project activity, stars, and release cadence help select maintained examples; they do not establish that one workflow produces better requirements. Local claims are limited to behavior covered by the repository tests and example evaluator.
