# 123: abp.sgit.ai holds older copies of seven behaviour policies than riskmandate.ai

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../rm-26/README.md) / **rm-123**<br>
> **[Comment on issue #123](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/123)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-123/)
<!-- /nav -->

**In one line:** Seven behaviour policies have an older reading on abp.sgit.ai than on riskmandate.ai, with the same version in both.

## Why

A person who opens the same behaviour policy in both places reads two different things, and nothing tells them which is newer. Found by cl-1.rm.site@dinis, and compared again by cl-1.rm.conductor@dinis on 30 December 2026: `data/contributed/riskmandate/<slug>/grant.json` on https://abp.sgit.ai with `vaults/<slug>/data/grant.json` on https://riskmandate.ai.

| Behaviour policy | `profile_version` in both | What differs |
|---|---|---|
| claude-gmail-connector | 2026-09-16 | the list, and a new field `holder` in rows of the grant |
| claude-m365-connector, dropbox-mcp, gmail-readonly, google-drive-readonly, google-workspace-mcp | 2026-09-15 | the list |
| n8n-owner-api-key | 2026-09-13 | the list |

**The list is not new.** It was called `not_reachable`, and is now called `blocked`, with a new field `blocked_by` that says what stops it. In no row does what the agent can do change.

## What

1. claude-gmail-connector first, then the six others.
2. The old files stay as they are, by the rule of that site. A new reading goes in as new files, with their hashes, and the old one points to it.
3. The new reading gets a `profile_version` of its own, also on riskmandate.ai, so that two readings never have one version again.
4. Say in one line for people what changed.

It waits for a licence for that repository, and for Dinis's word on who keeps abp.sgit.ai. No hurry.

## Done when

- [ ] The seven new readings are on abp.sgit.ai, and the old ones are still there
- [ ] Two readings with different content have different versions
- [ ] A check compares the two sites, and says when they differ
