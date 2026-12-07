# Source notes

Reviewed on 2026-09-13. These are design references, not requirements to copy every example or model-specific instruction into local skills.

- [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering?api-mode=responses): clear instructions, relevant context, examples and evaluation of prompt changes.
- [Skills](https://developers.openai.com/codex/skills): focused descriptions, progressive disclosure, explicit inputs and outputs, and trigger testing.
- [AGENTS.md](https://developers.openai.com/codex/guides/agents-md): global and project instruction discovery and layering.
- [Current model prompting guidance](https://developers.openai.com/api/docs/guides/latest-model): instruction conflicts, unnecessary approval pauses and proportionate verification. This URL can change with the current model; refresh it before making model-specific recommendations.
- [Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices#how-to-prompt-reasoning-models-effectively): direct goals, constraints and delimiters. Historical model-specific advice is not a universal Codex requirement.
- [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices): task-specific cases, explicit success criteria and comparisons informed by human judgement. The local cases do not depend on the hosted Evals platform.

Reviewed on 2026-09-30:

- [Anthropic skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): concise skills, degrees of freedom matched to fragility, copyable checklists for multi-step workflows, and "run validator, fix errors, repeat" feedback loops for quality-critical output. It also recommends testing a skill with a fresh instance that does not share the author's context.
- [Anthropic skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator): explain why an instruction matters instead of relying on capitalised absolutes, keep the prompt lean, and generalise from feedback rather than overfitting to one example.
- [Build skills](https://learn.chatgpt.com/docs/build-skills.md) (the Codex skills page moved here): one job per skill, front-loaded trigger words, and imperative steps with explicit inputs and outputs.

The publication boundaries and file ownership recommendations come from Daniel's local instructions and approved changes, not from a universal OpenAI policy. Structural validation and instruction inspection cannot establish a measured improvement in model behaviour.
