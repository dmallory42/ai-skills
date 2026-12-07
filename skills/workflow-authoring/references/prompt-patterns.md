# Task prompt patterns

Use only the fields that add information beyond the current conversation and existing instructions.

```text
Outcome: [observable result].
Context: [issue, error, relevant files or reproduction].
Boundaries: [important compatibility or scope constraints].
Done when: [observable behaviour and required verification].
Deliverable: [local patch, assessment, draft text or created PR].
```

Example implementation request:

> Fix the save failure described in this issue. Preserve the existing API contract. Verify the original failure path and report any remaining verification gap. Leave the result as a local patch.

Example instruction update:

> Update pr-create so an authorised PR creation does not require another wording approval. Keep description-only requests local and preserve the approval boundary for replies. Check the relevant instructions together and report which cases were inspected or executed.

These are illustrative prompts, not requests to execute those tasks while reading this reference.

## Replace vague or conflicting instructions

Instead of a mechanical shortening target:

> Remove repetition and unnecessary detail while preserving the problem, recommendation, supporting evidence and meaningful limitations.

Instead of attaching the same completion action to every PR-related request:

> Choose the deliverable from the request and conversation. A description-only request ends with a local draft. An authorised PR creation follows the shared publication policy and ends with a verified PR link.

Instead of prescribing exhaustive reasoning:

> Verify the reported failure path and distinguish observations from inference. Stop after relevant checks pass unless new evidence requires more investigation.

Keep these rules with their existing owners. Use the examples to revise the relevant instruction, not to copy another policy into every skill.
