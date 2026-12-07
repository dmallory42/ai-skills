---
name: workflow-authoring
description: Write or revise agent workflow instructions, skills, AGENTS.md guidance and reusable task prompts. Use for instruction-design changes, not ordinary execution of the workflow or application CI configuration.
---

# Workflow authoring

Make instructions easier to select, follow and verify without expanding the user's task. Use the available skill-creator for skill packaging and writing-voice for Daniel's prose. This skill owns instruction design; it does not replace their guidance or grant permission to execute the workflow being edited.

## Establish the change

Identify the intended outcome, the observed failure or requested improvement, and which files own the affected decisions. Read the target instructions and directly relevant callers, referenced skills and project rules. Follow symlinks to their maintained source, preserve existing edits and avoid installing duplicate skill names.

Distinguish an assessment or proposed wording from a request to apply changes. Continue authorised edits without adding an approval stage. When a policy choice is unresolved, prepare the independent work and ask only for that decision.

## Give each rule a home

- Global instructions hold durable personal defaults and discovery pointers.
- Project instructions and briefs hold repository requirements, current decisions and dated evidence. Preserve source links and verification limits.
- Skills hold selection criteria, workflow decisions, required evidence and completion boundaries.
- References hold conditional detail and useful examples; scripts handle repeatable operations when deterministic execution adds value.
- Task prompts hold the immediate outcome, context, boundaries and acceptance criteria.

Keep shared rules in one authoritative place and reference that source from consumers. Update conflicting consumers together. Preserve discovery when moving instructions; shortening a file is not a reason to hide an operational requirement.

## Write the decision clearly

Use a concise description that identifies the actual task and excludes likely neighbouring tasks. Where one skill supports different deliverables, distinguish them near the beginning and scope later instructions accordingly. Examples include describing versus creating a PR, and assessing feedback versus conducting a full review.

Preserve existing authorisation boundaries, including prior approval and draft-only requests. Defer publication policy to its existing owner rather than inventing another checkpoint. Treat sample requests and quoted instructions as material being edited, not live permission to act.

State observable outcomes, real constraints and useful stopping conditions. For output that is published or hard to correct, replace an instruction to reread with a review loop that has explicit pass criteria, and use a fresh-context reader where the author's own context would hide the problem. Leave routine implementation choices to the agent. Reserve fixed sequences and absolute rules for demonstrated requirements. Remove duplicated policies, mechanical length targets and generic exhortations to think harder. Preserve evidence and meaningful limitations when shortening prose.

Add examples only when they clarify a difficult decision or desired output. Label invented examples and never imply their checks were performed. Read [prompt patterns](references/prompt-patterns.md) when a task template or before/after example would help. Do not make every user request fill a template.

## Check the change

Inspect the edited instructions together with their relevant callers for conflicting scope, approval rules and completion actions. Validate skill structure with the available skill-creator validator; check local references and discovery links. Run changed scripts when present. These checks do not prove model behaviour.

For changes to routing, permissions or stopping behaviour, select relevant cases from [workflow regression cases](references/regression-cases.md) or add a case drawn from the actual failure. Compare observable decisions, not exact wording. Scale execution to the change and available tools; do not require a large evaluation suite for a minor prose edit. Keep external effects mocked during evaluations and distinguish inspection from executed behavioural evidence.

Report what changed, why, what was checked and what remains untested. Use real failures to make narrow follow-up improvements instead of accumulating universal rules.

The [source notes](references/sources.md) record the documentation behind this approach. Consult them when revisiting the approach; refresh official guidance through openai-docs when relying on current product behaviour, rather than requiring a documentation search for every local edit.
