# Confirmation snapshot

Read this reference only after the workshop is confirmed and the user explicitly asks for a confirmation snapshot.

## Output contract

- File name: `requirements-confirmation-[slug].md`.
- Use the user's requested output directory. Otherwise write to the active project root.
- Capture decisions already confirmed in the conversation. Do not restart discovery.
- Do not add implementation design, architecture, milestones, market analysis, or release planning unless those were explicitly confirmed.
- Mark unavailable but required facts as `Open`, not `TBD`; `TBD` is reserved for an explicitly requested PRD.
- Preserve meaningful user wording where it defines a boundary or acceptance threshold.

## Template

```markdown
# Requirements Confirmation: [Name]

**Status:** Confirmed
**Confirmed on:** YYYY-MM-DD
**Source:** Requirements Workshop conversation

## Outcome

[One paragraph describing the user, problem, and intended result.]

## Decision Record

| ID | Area | Confirmed decision |
|---|---|---|
| D-01 | [Area] | [Decision] |

## Included Scope

- [Included capability]

## Explicitly Excluded Scope

- [Excluded capability]

## Acceptance Criteria

- **AC-01:** [Observable, testable outcome]

## Assumptions

- **A-01:** [Declared assumption and why it is non-blocking]

## Dependencies and Risks

- **R-01:** [Dependency or risk and known constraint]

## Open Questions

- None blocking.
```

## Validation

Before saving, confirm that:

1. every decision came from an accepted answer or final user confirmation;
2. excluded scope is not restated as future committed work;
3. acceptance criteria are observable or explicitly marked open;
4. assumptions are not presented as user-confirmed facts;
5. open questions match the final conversation state;
6. the snapshot does not claim to be a PRD.
