---
name: debugging
description: Investigate a bug, test failure or unexpected behaviour using evidence and focused hypotheses before changing code.
---

Read the actual error, stack trace or logs and trace the affected code path. Reproduce the failure when feasible; for intermittent or production-only failures, use concrete logs, observed payloads and code-path evidence, and state what cannot be reproduced locally.

Test one hypothesis at a time with the cheapest useful check. Avoid stacking speculative fixes. If several hypotheses fail, revisit assumptions about the surrounding layers.

Fix the cause and verify the original failure path where practical. Add a regression test when it protects meaningful behaviour; otherwise use an appropriate targeted check. Distinguish confirmed results from inference and report remaining uncertainty. Do not turn a missing local reproduction into a gate on all further investigation.
