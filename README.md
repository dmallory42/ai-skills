# AI Skills

Personal skills for coding agents, kept in one place so their instructions stay consistent. Each skill has a `SKILL.md` entrypoint and any supporting files it needs.

## Skills

| Skill | Purpose |
|---|---|
| [workflow-authoring](skills/workflow-authoring/SKILL.md) | Write and check agent workflow instructions, skills and task prompts. |
| [writing-voice](skills/writing-voice/SKILL.md) | Plain, concise writing in Daniel's voice. |
| [external-communication-safety](skills/external-communication-safety/SKILL.md) | Prepare and verify approved external communications. |
| [pr-review](skills/pr-review/SKILL.md) | Review code thoroughly and report concise, scenario-first findings. |
| [pr-create](skills/pr-create/SKILL.md) | Write local PR text or create an authorised draft PR. |
| [debugging](skills/debugging/SKILL.md) | Diagnose failures with focused hypotheses and evidence. |
| [plan-lite](skills/plan-lite/SKILL.md) | Plan complex changes without unnecessary approval gates. |
| [definition-of-done](skills/definition-of-done/SKILL.md) | Select meaningful verification and report its limits. |
| [verification-loop](skills/verification-loop/SKILL.md) | Establish environment facts, bound retries and reuse verification evidence. |
| [unit-test-audit](skills/unit-test-audit/SKILL.md) | Assess unit and component tests for regression value and cost. |
| [e2e-test-audit](skills/e2e-test-audit/SKILL.md) | Assess E2E coverage, fixtures and CI execution. |
| [woopayments-e2e](skills/woopayments-e2e/SKILL.md) | Route WooPayments test execution to current repository guidance. |
| [wordpress-design-system](skills/wordpress-design-system/SKILL.md) | Check component APIs and tokens against the local package version. |
| [bro](skills/bro/SKILL.md) | Restate the last response in plain language. |

## Local discovery

Link selected complete skill folders from this checkout into each agent's supported skill directory. Codex uses `~/.agents/skills`; Claude uses `~/.claude/skills`; Pi uses `~/.pi/agent/skills`. Avoid installing the same named skill twice through different paths or packages.

The shared instructions use each host's available tools. MCP-dependent skills require the corresponding server to be configured separately. Reload the host after changing links or MCP configuration.

Review skills are read-only unless fixes are requested. Existing user authorisation carries across turns. Verification should match the change and repository requirements.
