---
name: pr-create
description: Creates draft pull requests, or writes and rewrites PR titles and descriptions, in Daniel's voice. Use whenever Daniel asks to create, open, draft or submit a PR, push and PR, or write or rewrite a PR description, even if he doesn't mention voice. Use it for the writing instead of generic or repo PR skills; follow those for repo mechanics.
---

# Creating a PR

Load the `writing-voice` skill and read its `references/examples.md` before writing the description.

"Write the PR description" means draft it only: save it to `~/.agents/drafts/YYYY-MM-DD-topic/description.md` and show it. Don't commit, push or create anything. "Create a PR" covers the whole workflow below, without a separate approval of the wording.

## Workflow

1. **Mechanics come from the repo.** Follow its PR skill, AGENTS.md/CLAUDE.md and `.github/PULL_REQUEST_TEMPLATE.md` for the base branch, changelog entries, milestone, labels and title format. Where the repo's writing guidance conflicts with writing-voice, writing-voice wins.
2. **Read the change as the reviewer will.** Read the full diff and commit messages against the base branch. Describe the final state of the change; leave out abandoned approaches and fix-ups, which stay in the commits.
3. **Write the title and description.** The title is imperative and under 70 characters. Fill in the template with the writing-voice rules. Reference the issue with `Closes`: when it exists in both GitHub and Linear, put `Closes #123.` and `Closes ABC-123.` on separate lines, because Linear only links PRs that name its ID. For a bug fix, name the PR that introduced it when you know it.
4. **Review before publishing.** Apply writing-voice's draft review to the title and description against the current diff. Use verified commands and preconditions in testing instructions; establish missing details or state the limitation rather than guessing setup or cleanup commands. Run every testing step you can run locally exactly as written; if you can't run one, say so in the description. Running the steps is your check; don't report the results.
5. **Push and create.** Commit any changelog entry with the change, push with `git push -u origin HEAD`, then `gh pr create --draft --body-file <file>`.
6. **Verify.** Fetch the PR, check its title, body, base and files, and give Daniel the URL.

After follow-up commits, compare the existing description with the new diff and revise stale claims. Recheck the draft even if its wording has not changed. Follow `external-communication-safety` for permission to publish an updated body; a voice check does not change existing authorisation.

When asked to rewrite or update Daniel's ("my"/"our") PRs, filter listings with `--author @me` (or verify `author.login`) and never edit another person's PR unless Daniel explicitly names it.

On public repos, say what the change does and leave internal platform detail to a linked private issue or PR. Match commit messages to the same visibility.

For UI changes, attach before and after screenshots with `--attach './before.png#Alt text'` on `gh pr create`, `gh pr edit` or `gh pr comment`, and reference them in the template's screenshots section. If the GitHub host doesn't support `--attach`, save the screenshots under `.scratch/` in the repo and tell Daniel where they are so he can drag them in.

Never mark a PR ready for review, request reviewers or merge unless asked.
