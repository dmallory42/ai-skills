---
name: pr-review
description: Assess pull requests, branches, commits, patches, and local diffs using Daniel's preferred review workflow and reporting style. Use when reviewing code changes or evaluating and addressing human or bot PR feedback. Produce concise, scenario-first, code-anchored findings and remain read-only unless the user separately asks for fixes.
---

# PR review

Assess the change thoroughly and report it briefly.

## Choose the review scope

- Full PR review: assess the change, verify relevant behaviour and prepare a local publication draft.
- Feedback assessment: investigate the specific human or bot claims and recommend a response. Expand only when evidence requires it; a full review or publication draft is not required.
- Local diff, branch, commit or patch review: assess the requested change locally. Prepare publication text only when requested.

Apply the sections below within that scope. Assessing feedback does not authorise implementing it; an explicit request to address it can authorise fixes after assessing the claim.

## Establish the review

1. Read the repository instructions and invoke any applicable repository review, language, security, or performance skills.
2. Select the right GitHub CLI for the target host from the URL or repository remote. Identify the base and head revisions. Inspect the PR description, linked context, changed files, commits, and check results when available.
3. Keep the reviewed branch and external systems unchanged. Do not edit the branch, submit a review, resolve threads, or post comments unless the user separately asks for that action. Isolated local setup, fixtures, and test data changes needed for verification are authorised as described below.
4. Read changed files with enough surrounding context to understand the full behaviour. Inspect callers, consumers, tests, and public contracts when a changed symbol can affect them.
5. Check out the changes locally in the repository's normal checkout, then restore the previous branch when finished. If the working tree is clean, switch branches without hesitation; do not skip a review just because another branch is currently checked out. Only stop and warn the user if uncommitted changes or other local state would block or be lost by the checkout.
6. Verify external API claims against version-relevant official documentation, SDK types, or an observed payload. Do not infer nullability from optional fields or defensive code.
7. Distinguish a failed check from a check that could not be run. Never report an unknown as a pass.

## Evaluate incoming feedback

Before turning human or bot feedback into a recommendation, task, reply, or implementation, assess the claim independently against the current change. A reviewer request, severity label, or approval status is context, not proof that the proposed action is necessary.

- Separate the reported problem from the proposed remedy. Check whether the problem is real, still present, introduced by this change, and significant for affected users.
- Assess proportionality and scope. Recommend the smallest response that addresses the demonstrated impact; do not automatically expand a small fix into additional refactors, tests, documentation, or publication work.
- Distinguish a verified requirement or merge blocker from a useful optional improvement, a separate follow-up, and feedback that is unsupported or already addressed. Cite the applicable rule before calling a suggestion mandatory. A communication label does not by itself establish that a standalone post is required.
- State your own recommendation and its reason before asking Daniel to choose. Preserve uncertainty when evidence is missing, and distinguish reviewer-reported verification from checks you performed.
- Reconsider when challenged, but change your recommendation because of evidence or a better argument. Explain that reason rather than simply adopting the latest opinion.

When only assessing incoming feedback, keep investigation focused on those claims; a full fresh PR review and unsolicited review draft are not required.

## Review priorities

Cover the dimensions that apply to the change. Include deploy and migration safety wherever files, schema, caches or versions can be out of sync mid-deploy. Report only issues supported by the code or a clearly stated verification gap.

## Verify behaviour before concluding

Treat a review request as authorisation to run relevant tests and end-to-end checks in an isolated local environment. Verify that the code and built assets under test match the reviewed revision. For changes affecting user behaviour or persistence, exercise the changed flow through the real UI or entry point, including relevant failure paths. For saves, inspect the submitted values and persisted state after reload. Documentation-only changes do not require a browser test.

Use fixtures when external integrations are unavailable, and state that limitation. Follow repository setup instructions and continue through routine setup problems where practical. Check for `agent-browser` (CLI) before concluding no browser tool is available, and inspect `docker ps` for running local environments before concluding a check cannot run locally. If verification remains blocked, report the specific blocker and what remains unverified. When delegating reviews to subagents, do not pass a subagent's "blocked" or "unverified locally" claim through to Daniel without first checking whether `agent-browser` or a local container can run the check. Clean up agent-owned processes and temporary test state when finished, preserving the user's existing environment.

Once the changed flow and relevant failure paths are verified on the reviewed revision, stop testing unless a failure, new change or specific unresolved risk warrants another check. Complete relevant checks you can perform before concluding or suggesting that a human perform them. Keep the repository's independent human approval requirement separate from technical verification.

Verify your own review suggestions before putting them in a draft — including anything surfaced by a subagent. Before claiming a token, API, or mock is missing or unused, check the resolved package version (including nested pnpm stores), the relevant MCP/docs, or actual execution; before proposing a test or DOM refactor, run the test or check the layout in the browser (reverting any temporary check edits afterwards). Drop any suggestion you haven't verified or mark it explicitly as an unverified question.

## Write each finding

Anchor every finding to the narrowest useful `path:line` location. Keep it to about three short sentences:

1. Start with a concrete scenario and the user, merchant, operator, or developer-visible symptom.
2. Explain the code cause briefly and cite the relevant line.
3. State the smallest useful fix or ask a precise question.

Use the repository's severity scheme when it has one. Otherwise use:

- Critical: security, data loss, production fatal, or a broadly unsafe merge.
- Major: blocking correctness, compatibility, or meaningful regression.
- Minor: bounded issue or worthwhile cleanup that should not block by itself.

Do not bury a simple issue in a prose paragraph or compress it into unexplained field names and status values. Separate independent problems.

## Present the assessment

Lead with the outcome: ready, needs work, or low confidence. Then list findings from highest to lowest severity.

For each finding, use a short title followed by the scenario-first explanation and a code link. Keep verification notes to one line in the form `what was checked -> result`.

If there are no findings, say that no blocking findings were found. Then name any meaningful residual risk, missing test, or check that could not be verified. Avoid a large checklist or dimension table unless the user asks for it.

Include useful non-blocking feedback when supported by the code; do not invent suggestions to fill a section. Use screenshots when they help substantiate UI findings.

Do not post the assessment to GitHub. Present it to the user for review. For a full PR review, include a concise, publishable review draft alongside the assessment without waiting for a separate request. Before writing the draft, load and follow `writing-voice` and `external-communication-safety` using the host's supported mechanism; read their `SKILL.md` files when there is no dedicated skill tool. Apply writing-voice's draft review before presenting the text. Voice rules summarised elsewhere, such as in CLAUDE.md, do not replace loading the skill. Save the draft in `~/.agents/drafts/YYYY-MM-DD-topic/draft.md`, with sources, local verification details and pending updates in `notes.md`, and present the draft text to Daniel. Drafting does not authorise posting. For feedback assessments and local reviews, draft publication text only when requested.

The assessment and the draft have different readers. The assessment is for Daniel and carries the evidence. The draft is for the PR author and carries only what they should change, in a sentence or two per suggestion; do not reuse the finding format above in it. Keep verification details in `notes.md`.

In the draft:

- Write each ask as the concrete fix with its reason in one clause. Leave out background the author already knows.
- Leave out how the author answered bot findings (CodeRabbit, Copilot and so on) unless their answer is dangerously wrong, such as dismissing a real security or data-loss finding. Still verify those answers and report them to Daniel in the assessment.
- Offer wording and doc nitpicks as inline ```` ```suggestion ```` comments on exact head-revision lines, keeping the original indentation, with the body saying they're inline. Post body and comments together through `gh api .../reviews`.
- Put each ask in one place only: don't repeat points already covered in the review body as inline comments (reserve inline comments for standalone, line-specific nits or suggestions).
- When the author is non-technical and works through an AI assistant, make each blocking finding a numbered, self-contained work order: title, evidence, then "Fix:" with file#line anchors, the APIs to use and a reference example. Put questions only the author can answer in their own section. Don't comment on the assistant in the review.

When Daniel approves posting and there are no blockers or open questions, submit it as an approving review (`gh pr review --approve`), not a comment.

Subagents drafting reviews need these rules in their brief.
