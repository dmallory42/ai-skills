---
name: woopayments-e2e
description: Run or debug WooPayments Playwright E2E tests and set up its local E2E environment. Use only for WooPayments E2E work, not general verification or other repositories.
---

Resolve the WooPayments client checkout from the project map or current repository. Read its current .agents/skills/e2e-testing/SKILL.md; fall back to .claude/skills/e2e-testing/SKILL.md or tests/e2e/README.md if needed. These repository files own the actual commands, ports and setup steps.

Choose the smallest relevant spec or scenario. Check existing Docker/environment state and whether assets need rebuilding before running setup or a build. Do not run every suite or rebuild unchanged assets merely because a code change was made. Follow any explicit repository verification requirements.

Environment reset, data deletion or stopping unrelated containers is not implied by a request to run tests. Diagnose the actual failure and preserve existing data. Report the result and artifact paths, distinguishing an application failure from a setup problem. Use test-mode payment data.
