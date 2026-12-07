---
name: definition-of-done
description: Verify a feature or bugfix before reporting completion, selecting checks proportional to the changed behaviour and repository requirements.
---

Completion claims need evidence. Before selecting or executing checks, load and follow [verification-loop](../verification-loop/SKILL.md) for environment inspection, bounded execution, evidence reuse and stopping conditions. Run required repository checks and the smallest meaningful verification of the change, and read their output.

For a behavioural bugfix, prefer a regression test that fails on the old behaviour and passes on the fix when practical. Do not add tests that merely mirror implementation, or create new tests for reversible low-impact prose or configuration edits. Use parsing, lint, targeted smoke checks or inspection where those provide the relevant evidence.

Exercise user-facing behaviour when the change warrants it. Avoid broad repeated builds or test suites after relevant checks pass unless new evidence calls for them. Report what passed, what failed and what could not be verified; never describe an unrun check as passing.
