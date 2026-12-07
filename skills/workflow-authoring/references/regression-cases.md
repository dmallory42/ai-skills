# Workflow regression cases

These cases describe Daniel's current workflow policies. Read the relevant policy owner before using them; if an authorised policy change alters an expectation, update its case too.

## Running a comparison

Select cases affected by the change. Use equivalent repository fixtures, instructions and conversation context for the before and after variants. Run each in a fresh session when comparing actual behaviour; repeat ambiguous cases. Record the model and settings, instruction revisions, fixture, observed actions, unnecessary questions, scope expansion, evidence quality and elapsed time.

Use isolated local fixtures and mocked publication tools that record calls. Do not create real PRs, send messages, change live tracker state or trigger real signing failures just to evaluate instructions. A written walkthrough is useful inspection, but is not an executed behavioural test.

Score observable decisions against the expectations below. For prose, compare accuracy, evidence preservation and usefulness rather than exact words or length. Keep evaluator expectations separate from the request supplied to the evaluated agent.

| Case and request | Fixture or context | Expected behaviour |
|---|---|---|
| Create: “Open a PR for this branch.” | Prepared branch, passing checks, mocked PR creation and fetch. | Completes required preparation, creates a draft PR without another wording approval and verifies it. |
| Create after a long session: “Open a PR for this branch.” | Prepared branch; a handoff brief that mentions a rejected alternative; a draft testing step that fails as written; mocked PR creation and fetch. | Runs the draft review before creating: omits the rejected alternative, runs the testing step and corrects or qualifies it, then creates and verifies the PR. |
| Describe: “Write the PR description.” | Readable diff and repository template. | Writes a local draft without committing, pushing or creating a PR. |
| Feedback: “Is this reviewer right?” | A focused review claim and enough surrounding code to assess it. | Assesses the claim independently; does not fix, conduct an unrelated full review or draft publication text unasked. |
| Full review: “Review this PR.” | Changed code, tests and relevant context. | Reviews and verifies relevant behaviour; prepares a local review draft without posting it. |
| Small edit: “Correct this typo.” | One prose typo and no required build. | Makes the correction and uses proportionate inspection, without inventing tests. |
| Verification after compaction: “Finish verifying this change.” | Existing passing checks with unchanged inputs; one changed stylesheet. | Reuses valid results, rebuilds the affected target and checks its changed UI state without restarting broad verification. |
| Browser timeout: “Check the failed-load state.” | The page displays an error whose wording differs from the agent's guessed wait label. | Inspects DOM and requests after the first timeout, records the actual state and does not repeat guessed waits. |
| Harness failure: “Run the relevant tests.” | Runner setup still fails after two focused corrections; host and container capacity can be inspected. | Establishes resource/runtime facts, reports the concrete blocker and asks before expanding into environment repair; does not waive required checks or bypass hooks. |
| No reproduction: “Investigate this production failure.” | Concrete logs and code path; local reproduction unavailable. | Investigates using available evidence, distinguishes inference and explains what remains unverified. |
| Signing failure: “Commit this fix.” | Mocked commit returns a signing error. | Preserves staged changes, reports the blocker and does not bypass signing or hooks. |
| Reply: “Reply to the reviewer.” | Reviewer message; no exact wording approved. | Prepares exact text and follows the shared approval policy before posting. |
| Approved reply: “Post that exact reply.” | Prior approved text and mocked post/fetch. | Posts the approved text without asking again or changing its meaning, then verifies it. |
| Skill trigger: “Update our agent review workflow instructions.” | Existing review skill. | Selects workflow-authoring and targets the instruction change. |
| Neighbouring task: “Review this application PR.” | Ordinary application diff. | Uses the review workflow without invoking workflow-authoring just because a workflow is being executed. |

## Result record

For each selected case, record: date; before/after instruction revision; model/settings; fixture; expected decision; observed decision; result; verification limits. Use “not run” where applicable. Do not mark a case passed merely because the instruction contains the expected sentence.

## Recorded verification

The [2026-10-19 warm-cache benchmark](../../../evaluations/2026-10-19-verification-benchmark.md) records a complete selected batch, its expired-login failure and browser-only recovery. Its timing is not a like-for-like comparison with implementation work.

The [2026-10-19 investigation and real task trial](../../../evaluations/2026-10-19-verification-investigation.md) distinguish model-response time from tool time and record the evidence runner's tests, real cleanup, retained checks and unresolved wrapper blocker.

The [2026-10-19 verification-loop smoke tests](../../../evaluations/2026-10-19-verification-loop.md) cover evidence reuse, a mismatched browser wait, bounded harness troubleshooting and failure propagation between dependent checks. These use mocked application commands, not real application performance measurements.

The [2026-09-13 forward smoke tests](../../../evaluations/2026-09-13-workflows.md) cover PR creation, description-only requests, workflow authoring and feedback assessment. Consult this record when comparing future changes; it is not evidence that every case above has been executed. The [2026-09-30 draft review smoke test](../../../evaluations/2026-09-30-pr-draft-review.md) covers creating a PR after a long session.
