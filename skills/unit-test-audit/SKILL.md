---
name: unit-test-audit
description: Audit unit and component tests for regression value, misleading assertions, mock drift and unnecessary cost, either across a path or for the tests a PR or branch adds. Use for an explicit test-quality review or audit.
---

Read the tests alongside the source and relevant consumers. Identify what real regression each test detects. Report findings by scenario with code anchors; an audit does not authorise edits or test deletion. Implement changes only when requested.

Read the repo's own test rules first: the nearest `AGENTS.md`, `CLAUDE.md` or `TESTING.md`, test skills under `.agents/skills/` or `.claude/skills/`, and any test-quality checkers they name. Repo rules win on conflict, for example a coverage minimum. Run their static checkers even when not running tests, say so if one errors, and cite the rule file behind each finding it drives.

Prefer the cheapest check that observes our behaviour. Inspect:
- Tests that repeat framework behaviour, private implementation calls, constants or mocks without exercising production logic.
- Assertions that can pass when the relevant action never happened; async work that is not awaited; broad exception catches; skipped or conditional assertions.
- Assertions inside a mock callback or filter that production code runs within `catch ( \Throwable )`. The failed assertion is caught, so the test fails later on a symptom, or not at all. Record what the callback received and assert after the call returns.
- Mock responses that drift from an external contract. Check the relevant SDK/types or documented API version before making a contract finding.
- Duplicate cases, unbounded parameter matrices and repeated expensive setup. Preserve distinct regressions rather than optimising solely for test count. Keep a provider row whose name states a requirement, such as a rejected scheme or an error code, even when it shares a branch with another row today.
- The same behaviour tested through an entry point and again through the helper it calls. Keep helper tests only when the helper has its own callers, on the same class, or a branch the entry point can't reach.
- Ghost tests after a refactor, which assert that removed code is gone, and comments or docblocks that describe how the code used to work. Check `git log -S` before calling something removed behaviour.
- Nondeterminism from real clocks, shared mutable fixtures, network calls or leaked state. Verify setup/teardown and test isolation, including the framework's base test case (for example `WP_UnitTestCase` resets superglobals and the current screen) before claiming state leaks.
- WordPress/PHP hooks, globals, options, namespaces and lifecycle expectations. Follow the repository's Docker and PHPUnit setup.

Before proposing a deletion, prove nothing is lost:
1. Decide clear cases by reading: an identical twin with the same input and expected value, or a test that only checks a type, fixture shape or constant. Say whether the twin is identical or a subset, and what the kept test asserts that the candidate doesn't.
2. For the rest, break the behaviour the candidate guards (flip the condition, drop the branch, change the value), run the tests you would keep, and confirm one fails. If none fails, keep the test or fold it into a provider row. Before reporting a gap, or that nothing catches a break, search the whole suite, not just the file.
3. Call a test "cannot fail" only after a real production break leaves it passing.
4. For a constant pin, check the behaviour tests don't pass the same constant; if they do, a rename passes them too. Switch one to the literal callers use before deleting the pin.
5. If you can't run tests, trace the broken path by hand and say so.

For a PR, branch or diff, audit only the tests it adds or changes; mention a pre-existing test only if it is serious and next to the change. Grep the suite for the code under test and the new test names before accepting a new test, since a parallel PR may already cover it. State new test methods against production lines changed. Accept no new tests when the PR gives a reason, such as wiring, config or copy changes. Keep findings non-blocking unless a test hides a real failure. Treat added setup or teardown as "benefit unproven" unless the PR shows a failure without it and none with it in the same order.

Lead the report with tests that hide real failures, then rewrites, then optional trims. Keep trims and the list of tests judged fine brief. Compute or measure a runtime cost before reporting it.

Use existing CI results or a focused baseline where useful. Do not run a full suite automatically. For requested fixes, run affected checks and compare behaviour/runtime where relevant. Do not change an expected value solely to make a red test pass; verify whether the intended contract changed. After a deletion, remove the test's leftover fixtures and mentions in docblocks. Propose deletion, rewrite or a new regression case with a concrete reason, and report uncertainty explicitly.
