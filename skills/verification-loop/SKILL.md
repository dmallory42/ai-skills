---
name: verification-loop
description: Plan and execute bounded verification for code changes, including builds, tests and browser smoke checks. Invoke before running checks and when verification repeats, stalls or hits environment failures. Not a substitute for repository requirements or a general environment-repair task.
---

# Verification loop

Verify the requested change, not every possibility. Run the required checks, reuse valid evidence, and stop when the agreed checks are complete.

## Before running anything

- Read the repository instructions, runner configuration and existing results.
- Check only the environment facts the checks depend on: checkout and changed files, runtime and dependency versions, the active URL, build freshness, credentials source, flags, and which database a test will touch. Confirm a test database is separate from real data before destructive setup.
- Before parallelising, check CPUs, memory and the Docker VM limits, and whether workers share a database, port or build directory. Honour configured limits; don't run a benchmark just to pick a worker count, and don't default to serial without a reason.
- Local environment notes may live in `~/.pi/agent/verification-environments/`. Treat them as dated and recheck facts that change.
- Don't call a failure environmental or pre-existing without evidence.

## Pick a finite check set

Tell the user what you'll check and what counts as done; small routine fixes don't need this. Separate required repository checks from behaviour-specific evidence, and pick the smallest commands and representative browser scenarios. Don't add a full build, broad suite or extra scenario by default.

For multi-step work, keep a ledger in the task's scratch directory: check, scope/version, result and evidence, rerun condition. Record what actually ran. Results from earlier in the conversation still count when their inputs haven't changed, including after compaction. For command batches, use the [evidence runner](references/execution.md).

## Run without blind retries

- Once the set is agreed, run it. Batch independent checks; don't replan between routine steps.
- Preserve every exit status. Chain dependent checks with `&&`; never use a `;` chain whose last command can hide an earlier failure. Stop downstream checks when their build or setup fails.
- Check that a passing command actually checked something: an exit-zero wrapper that found no files verified nothing.
- For runs over a minute, keep the command, start time, output and exit status inspectable, and give an update after two minutes. Don't kill a slow check that is progressing.
- In browsers, inspect the DOM, accessible names and URL before choosing a locator or wait. Detect login redirects first. After a timeout, inspect the page and requests once instead of guessing another label.
- Capture each UI state once and reuse the screenshot unless that UI changed.

## Contain troubleshooting

1. Read the first useful error, state one hypothesis and the single change that tests it.
2. Make that change and rerun only the failing check.
3. After two focused corrections, or five minutes without reaching the intended check, stop and report the blocker. Ask before taking on broader environment repair.

Don't rotate between runners, mocks and config without new evidence. If a required wrapper fails because of its own assumptions, an equivalent direct command is evidence, but report it and still run the wrapper once its prerequisite holds. Never bypass hooks, signing or safety checks. Product bugs within the task still need fixing; after a fix, rerun the failing scenario and the checks it affects.

## Finish

Before repeating a passed check, name the input that changed and why it invalidates the result. Rerun only what that input affects.

When the checks pass, restore temporary fixtures and config, review the diff and report briefly: `check -> result`, any blocker or limit, and cleanup status. This skill doesn't authorise commits, pushes or external messages.
