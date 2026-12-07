---
name: e2e-test-audit
description: Audit E2E specs and their CI execution for critical-flow coverage, flaky setup, silent passes and unnecessary runtime. Use for E2E or Playwright/Cypress test-quality reviews.
---

Read the changed or targeted specs, page objects, fixtures, application paths and the CI that executes them. Keep a PR review within the PR's scope. An audit is read-only unless the user requests fixes.

Prioritise frequently changing, high-impact flows. Identify the full-stack risk each spec protects and whether a cheaper unit, component or API test protects the same risk.

Inspect:
- Selectors tied to incidental markup, fixed sleeps, broad retries and overly weak assertions that mask a product regression.
- Setup that bypasses the behaviour being claimed, stale authentication/state, shared users or orders, and cleanup that leaks across workers.
- Conditional skips, catch-and-continue code or fallback branches that make CI pass without testing the flow.
- Mock/data drift and whether the test represents supported external contracts.
- CI path filters, browser/dependency caching, sharding, fixture costs, retry policy and failure artifacts. Do not confuse a locally passing spec with proof of CI behaviour.
- WordPress lifecycle, checkout mode and payment/webhook prerequisites when relevant; follow repo instructions and use test-mode data.

Read recent CI evidence for the baseline. Run a focused representative spec only when useful; do not default to a full local E2E suite. Report whether a failure is product behaviour, test setup or infrastructure and cite the evidence. Prefer fixing the cause over raising timeouts or retries.

For requested changes, preserve critical full-stack flows, move isolated logic to lower-level checks when appropriate, and verify touched specs. Never delete a test just because it is slow, or change expected behaviour merely to turn CI green. Report concrete keep/rewrite/move/delete recommendations without inventing items in every category.
