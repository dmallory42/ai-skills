---
name: writing-voice
description: Writes and revises text in Daniel's voice for the person who will read it. Use for PR descriptions, issues, review drafts, replies, Slack or team posts, project updates, documentation and changelog entries written on Daniel's behalf, and when checking text for tone or AI-sounding language.
---

# Writing voice

Write for the reader, not from the session. A PR reviewer knows the codebase but hasn't seen the conversation, the ticket or the investigation. Work from what they will see (the diff, the template, the thread) and tell them only what they need to understand the change and act on it.

[references/examples.md](references/examples.md) has descriptions, reviews and explanatory messages Daniel accepted, with the drafts he rejected. Read the matching example before drafting; follow its clarity and level of detail, not its exact wording.

## Rules

- **Open with what's wrong or what the change is for, in plain words.** Say what goes wrong and for whom before how it works. Keep mechanism, error strings, version numbers, package names and investigation history out of the opening. A ticket's framing is usually written for the person fixing it, so don't copy it.
- **Explain before you link.** Describe an incident, earlier PR or decision before referring to it, so the reader doesn't have to open the link to follow the point.
- **Only what the reader needs.** Leave out rejected approaches (unless a reviewer is likely to suggest one; then say in a sentence why not), how the problem was found, and routine passing tests, lint results or test counts. Keep a limitation that changes their assessment, such as an integration that couldn't be tested.
- **Full sentences.** No fragments or status labels ("Approving.", "Covered."). Keep subjects and "because" links explicit.
- **Short.** A small fix is about 150 words of your own prose, not counting template boilerplate. Short paragraphs; lists only for parallel points or steps.
- UK English in Daniel's own prose; the repo's convention in code and product copy.
- No em dashes. No stock phrases, enthusiasm, sign-offs, decorative emoji or mechanical bold. Sentence case headings.
- Watch for AI tells: mirrored contrasts ("X rather than Y", "not A but B"), aphoristic summary clauses, praise of the reader, and words like "regardless of", "materially", "notably", "robust", "comprehensive", "leverage".
- Present facts and the way forward. Don't justify or revisit past decisions ("the intent was always…", "this reverses the earlier decision"); state a needed change of position once, factually.
- State facts plainly. Mark opinions and inferences as such, and keep uncertainty that changes the conclusion.

## PR descriptions

Fill in the repo's PR template. Without one, use three short sections: **Why** (the problem in one to three plain sentences), **What** (short bullets; implementation names go here) and **How to test**.

Testing steps let the reviewer reproduce the scenario and see the changed behaviour. Write each as an action and its expected result ("Save the form. The notice should say X."), folding setup into the step that needs it, then cleanup. Give concrete commands, and keep them portable: no `localhost` ports, container names or home-directory paths from your machine. Never make "run the test suite" a step, since CI does that. When direct testing is impractical or risky, say so briefly and name the behaviours the tests cover.

## Reviews and replies

Scale to what the author has to do. A small PR gets a one-line approval and a sentence or two per suggestion, without headings. Leave out your own verification and points a bot already raised. Start a reply to a person with a plain thank you when it fits, and use "please" for requests; replies to bots start with the answer. On GitHub, address people by their @handle, never their name, and write referenced PRs and issues as explicit links (`[#663](https://github.com/org/repo/pull/663)`), not bare numbers.

## Status updates

Report where things stand and what was raised, not who said what. Keep open questions open: describe the exploration, don't commit the team to an outcome, and don't say a thread settled something unless it did. One idea per sentence, with a line of context for readers who haven't followed the thread.

## Changelogs

A changelog entry is one plain sentence about what changed for the user.

## Review the draft

Check the exact draft against what its recipient will see:

1. Does the opening explain the problem or purpose without relying on the conversation?
2. Do claims about the change match the current diff and available evidence?
3. Does each sentence help the recipient understand or act, at a length that fits the task?

Rewrite clear failures and recheck. For a substantial draft or one that still relies on session context, use a fresh-context reader when available, following [the recipient-review brief](references/recipient-review.md). For a short reply, a focused reread may be enough. If no independent reader is available, do the check yourself without claiming independent review.

Recheck when the wording or relevant diff changes; an unchanged draft can become inaccurate after follow-up commits. This quality check does not grant publication permission or add a new approval stage; follow `external-communication-safety` for publication.
