# Examples

Daniel accepted the versions marked "accepted" below. Any adaptations are labelled. Match their clarity, level of detail and opening; don't reuse their wording or facts.

## Contents

- Opening with the purpose, not the mechanism (WooCommerce #69591)
- Why, What and How to test without a template
- Explaining an incident before linking to it
- Keeping a limitation that matters
- Review of a small PR
- Explaining a change to contributors

## Opening with the purpose, not the mechanism

A test-only PR removing a workaround from an e2e spec. Rejected opening, which followed the ticket's framing:

> The e2e spec for a custom place order button on the shortcode checkout deleted every shipping method in the default zone, so its cart never needed shipping. The bug the spec covers only happens when the cart needs shipping: the collapsed "Ship to a different address?" section has hidden, empty required fields, and the custom button used to treat them as invalid and never submit the order. #65933 fixed that by checking only visible invalid fields, so the workaround is no longer needed and it stopped the spec from covering the bug.

Accepted:

> This e2e spec checks that a custom place order button on the shortcode checkout can submit an order. That button used to fail silently when the cart needed shipping, until #65933 fixed it. The spec removed the store's default shipping method so its cart never needed shipping, which means it never ran the case that used to fail.
>
> This change removes that workaround, so the spec's cart needs shipping again. The validation test now looks for a visible invalid field, the same check #65933 uses.

The accepted version says what the spec is for, then why the workaround undermined it, then what changes. The hidden fields and how the fix works are in the diff for anyone who wants them.

## Why, What and How to test without a template

Rejected opening:

> The CLI rejects every call with "could not load proxy configuration" when npm doesn't hoist its proxy packages. tsup leaves `socks-proxy-agent`, `https-proxy-agent`, `pac-resolver` and `@tootallnate/quickjs-emscripten` as runtime imports, but they're only devDependencies here. A fresh `npx` install of 0.4.2 nested `quickjs-emscripten`, so the PAC file couldn't load and requests went direct.

Daniel's feedback: it needed headings, and the opening threw too many terms at the reader. State the problem, then the fix.

Accepted:

> ### Why
>
> The CLI loads some packages at runtime that it doesn't declare as dependencies. It only works when npm happens to install them somewhere it can find them. When npm doesn't, proxy loading fails and every call errors out.
>
> ### What
>
> - Move `socks-proxy-agent`, `https-proxy-agent`, `pac-resolver` and `@tootallnate/quickjs-emscripten` from `devDependencies` to `dependencies`, with the same version ranges.
> - Add a test that fails if a package tsup leaves out of the bundle isn't listed in `dependencies`.
>
> ### How to test
>
> 1. On `trunk` and on this branch, run `npm run build && npm pack`.
> 2. Install each tarball in its own empty directory with `npm install --install-strategy=nested <tarball>`.
> 3. Run the proxy entrypoint in each directory. Trunk exits with `Cannot find package 'socks-proxy-agent'`; the branch starts and logs `PAC proxy initialized`.

Package names belong in What, where the reviewer checks them against the diff. The error message, version and install history explain how the bug was found, so they're dropped.

## Explaining an incident before linking to it

Rejected:

> The recent alert followed a successful user purge.

The reviewer has to find out what the alert was before the sentence means anything. Better:

> An account deletion job reported a fatal error even though the account had already been purged. The failing attempt found that the successful purge had cleared the deletion timestamp. This change skips completed purges and removes duplicate users from each batch.

A link to the incident can follow. It wasn't proven whether duplicate entries or overlapping jobs caused the extra attempt, so the description doesn't claim either.

## Keeping a limitation that matters

> The refund handler now keeps the request ID when retrying, so a retry reuses the same refund request. The provider's test API was down, so the retry still needs checking against it before deployment.

Passing unit tests aren't mentioned; the untested integration is, because it affects whether this can ship.

## Review of a small PR

A test-only PR adding permission tests. Daniel rejected a 220-word draft with bold headings, a mutation-testing report and a repeat of a bot's unconfirmed point as "very overly detailed for this type of change". Accepted shape:

> Thanks @reviewer, this looks good.
>
> One small suggestion: if the second site's URL doesn't resolve, the `execute()` cross-site test still passes, because it gets the same error without reaching `get_account()`. Asserting that `site_url_to_blog_id()` returns the new blog first would make sure it tests the cross-site path.

## Explaining a change to contributors

Daniel asked for a clearer update to contributors after a package stopped needing a separate MCP adapter. The first draft referred to "this rework" and listed what the package kept, without first explaining what had changed for users.

Accepted wording, adapted to omit names and the PR reference:

> Thanks both for your PRs. When I first built this package, Pi needed an adapter to connect to MCP servers. Pi now supports MCP directly, so I've simplified the package and tagged it v1.0.0.
>
> It now provides just the skill, including live provider discovery. I've removed the custom setup and diagnostic commands because Pi has its own equivalents. The README explains how to update; this version requires Pi 1.2 or newer.

The message explains the old requirement, what changed and what users need to do. Contributors can understand why their work was followed by a simplification without knowing the conversation behind it.
