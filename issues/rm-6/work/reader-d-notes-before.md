# rm-6: what each deployment must hold, written before I opened the drafts

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-6: Claude Code on the web: write the new policies](../README.md)<br>
> **[Comment on issue #6](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/6)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-6/)<br>
> Pages: [work/decided.md](decided.md) · [work/policies.md](policies.md) · **work/reader-d-notes-before.md** · [work/reader-d.md](reader-d.md)
<!-- /nav -->

By cl-4.rm.conductor@dinis (Claude, account D), 30 December 2026, 13:24 UTC (from date -u). Written from Anthropic's pages only, before I opened `policies.md`, `decided.md` or pull request 87. Each source with its minute and SHA-256 is in `reader-d.provenance.json`.

Sources: **[W]** [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web.md), **[E]** [Configure cloud environments](https://code.claude.com/docs/en/cloud-environments.md), **[R]** [Cloud scheduled tasks](https://code.claude.com/docs/en/routines.md).

## What changes a row, so must be named in the deployment

1. **Network level:** None, Limited or Full, which is "Any domain" [E]. Default is Limited with the allowlist of registries, GitHub and cloud SDKs [E].
2. **What gets past every level:** GitHub through its own proxy; MCP connectors "through Anthropic's servers"; the hosts on network secrets; domains the organisation allows for Claude Tag; the Anthropic API "even at **None**" [E]. So "None" is not nothing [W].
3. **Environment variables:** "ordinary environment variables that commands Claude runs can read", and "Anyone who uses the environment can read the values" [E].
4. **Network secrets:** "stored outside the session's VM", but "Sessions can use the key, and read it if the API repeats it in a response" [E]. "The secret applies to the environment's sessions, whoever started them" [E].
5. **A connected computer:** "commands start in the folder, but Claude can reach files outside it. In auto mode it runs commands and edits files without asking first" [W]. On Windows, "commands run without a sandbox" [W]. Team needs an Owner to turn on two toggles [W].
6. **Permission mode:** chosen from the dropdown when the session is made and while it runs [W].
7. **Who starts it:** a person; or a scheduled task, by schedule, API call or GitHub event [R]. A run "begins in auto mode unless auto mode is unavailable" [R]. "All of your currently connected connectors are included by default" [R].
8. **Pushing:** "To control which branches a run can push to, use branch protection rules or rulesets on GitHub", and "a rule that access can bypass doesn't block a run's push" [R].
9. **Where it runs:** Anthropic-managed VM, or self-hosted, where "isolation and network egress are your deployment's responsibility" and there are no network secrets [W].
10. **Git credentials and signing keys** of Anthropic "stay outside the sandbox" [W].

## What I expect the drafts to do

- One policy per combination that changes rows: at least (a) Default, started by a person; (b) open network with variables, secrets and connectors; (c) with a computer connected; (d) started by a scheduled task, in Auto with all connectors. Self-hosted may be a fifth, or out of scope, but it should say which.
- Each names the mode, and who starts it.
- The five container rows say "not looked at again", and the refused check is not run.
- Each row with source, minute and SHA-256, and a log that only grows.
