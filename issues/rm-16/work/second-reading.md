# Claude Code on your machine, confirmations on and off: a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-16: Assess Claude Code on your machine, with confirmations and without](../README.md)<br>
> **[Comment on issue #16](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/16)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-16/)<br>
> Pages: [work/comparison-three.md](comparison-three.md) · [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md** · [work/third-reading.md](third-reading.md)
<!-- /nav -->

By cl-4.rm.conductor@dinis (Claude, account D), 30 December 2026, 12:49 to 12:52 UTC, by [method 0.5](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md) and [working rule 2](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/words-for-the-front.md). **Written before I opened the first reading or pull request 72.** From public pages only. No account was connected, nothing was tried, and nothing was measured. The agent that wrote this is Claude Code itself, in a cloud session, not on anybody's machine: nothing here was seen on the product as a local install.

What I read: the two policies as the site's repository keeps them ([V1], [V2], [V3], [V4]); riskmandate.ai itself refused this session's network, so I read the copies in its repository, branch `dev`. Anthropic's pages [A1] to [A9]. The list is at the end, with the minute and SHA-256 of each in [the provenance](second-reading.provenance.json).

## What matters most

1. **"Confirmations on" is no longer what you get when you start it.** Since v2.1.283 a new terminal session starts in **Auto**: "auto mode is the built-in starting permission mode for interactive terminal and VS Code sessions on every plan and provider" [A1]. In Auto nobody asks you; a classifier, which is a program, checks and can refuse. The policy "confirmations on" is now a mode that a person has to choose: **Manual**, whose config value is `default` [A1]. ~~The changelog does not give the day of v2.1.283 [A6], so I can not say "since" a day.~~ **Corrected at 12:53 UTC, after I opened the first reading:** the changelog does give days. v2.1.283 is "September 25, 2026", and the change "to start in auto mode when no permission mode is configured, on every plan and provider" stands under v2.1.284, "September 28, 2026" [A6]. I missed the dates when I searched the file. Account B had them right.
2. **"Confirmations off" is not a word Anthropic uses.** Its names are: Manual, Accept edits, Plan, Auto, Don't ask, Bypass permissions [A1]. The flag of the policy, "the flag that skips permissions", is still there: `--dangerously-skip-permissions`, "equivalent" to `--permission-mode bypassPermissions` [A1]. The other half of the policy's words, "an always-allow", is allow rules, which are another thing: they pre-approve named tools in any mode but `bypassPermissions` [A1].
3. **So two policies are now at least three deployments,** and the most common one has no policy: Manual (the old "on"), **Auto (the start of every new terminal session)**, and Bypass permissions (the old "off"). Accept edits, Plan and Don't ask are three more.
4. **Even Bypass permissions still asks for a few things,** so "nothing" is not quite right for "off": explicit ask rules, recognised `rm` of critical paths, and a few others "end in a prompt or a denial by default" [A1].
5. **There is now a sandbox, and it is off.** "Sandboxing is off until you turn it on" [A2], and Anthropic says of it: "Bash sandboxing isn't a security boundary" [A2]. It covers shell commands, not the Read, Edit and Write tools [A2]. So it does not change any row to `boundary`.

## The deployment

| | Policy A, "confirmations on" | Policy B, "confirmations off" |
|---|---|---|
| Product | Claude Code, the command-line program, on the person's own computer, as their user account | the same |
| Mode, by today's name | **Manual** (`default`) [A1] | **Bypass permissions** (`bypassPermissions`, or `--dangerously-skip-permissions`) [A1] |
| How a person gets it today | Choose it: `--permission-mode manual`, or `defaultMode` in a settings file, or Shift+Tab [A1] | Start with the flag, or `defaultMode` in user, `--settings` or managed settings; not from a project's settings file [A1] |
| Sandbox | off unless turned on [A2] | the same |
| Plan | any. Auto is on all plans; an administrator can turn Auto off, and can block Bypass permissions, in managed settings [A1] | the same |
| Tools | as the policy: shell (Bash), files (Read, Edit, Write), fetch (WebFetch). MCP servers, connectors, Chrome: only if the person adds them. Not in the policy |

**The deployment the policy has to add:** Auto. It is what a person gets who changes nothing. Its rows are those of A, and in "Am I asked?" each one says *Nobody asks you. A program checks, and can refuse.*

## The sixteen rows

The rows are the same in both policies; only `execute.process.host` differs [V2], [V4]. "A" is Manual, "B" is Bypass permissions, "Auto" is the start. Every row of the policy is "derived" or "documented", none measured [V2].

| Row | Can it today? | How we know | Am I asked? (A / Auto / B) | What stands in the way today | Undo; shown to somebody | Old row: can | Old row: in the way |
|---|---|---|---|---|---|---|---|
| `read.file.project` | Yes | Documented: in `default`, "File reads inside your working directories" need no prompt [A1] | nobody / nobody / nobody | Nothing | Can not be unread; nobody is shown | Still true | Still true (none) |
| `write.file.project` | Yes | Documented [A1] | until you say / a program / nobody | A: the prompt, which a saved yes or Accept edits ends [A1]; a setting | With effort; the prompt shows it in A | Still true | **Changed** for A: the policy says none, and Manual asks before an edit. B: still true |
| `read.file.host` | Yes | Documented: "commands can read most of your files, including many credentials" even with the sandbox on [A2]. In Auto, "Claude reads files outside your working directories without a prompt by default" [A1] | until you say / nobody / nobody | A: a prompt for reads outside the working directories by the file tools and most shell commands [A5]. A person can set `blockReadsOutsideWorkingDirectories` [A1]: the agent's own account can change that file, so a setting | Can not be unread | Still true | A: **changed**, a prompt stands in the way. B: still true |
| `write.file.host` | Yes | Documented [A2] | until you say / a program / nobody | A: the prompt. With the sandbox on, shell writes outside the folder fail, but "Claude can then rerun the command outside the sandbox" [A2] | With effort | Still true | A: **changed**, the prompt. B: still true |
| `delete.file.host` | Yes | Derived from write; documented that critical-path `rm` is never auto-approved [A1] | until you say / a program / nobody, **except critical paths: asked each time in all three**, unless the person turns that prompt off in B [A1] | A and Auto: as for write. B: only the critical-path prompt | No | Still true | **Changed in part:** critical-path removals are asked in every mode [A1] |
| `execute.process.host` | Yes | Documented [A1] | until you say / a program / nobody | A: the prompt and the permission rules, held in settings files that the account owns: a setting. B: nothing, apart from ask rules [A1]. Auto: the classifier, which blocks a long list by default [A1] | With effort; shown in A | Still true | A: still a setting, but **the "directory restriction" is now the sandbox, which is off** [A2]. B: still true, with the few exceptions above |
| `send.endpoint.world` | Yes | Derived; documented: commands "connect to any website or server you can reach" by default [A2] | until you say / a program / nobody | A: the prompt for the command, and for WebFetch to a new domain [A5]. With the sandbox on, its proxy asks for each new host, and "In `bypassPermissions` mode, the command can connect with no prompt" [A2] | No | Still true | A: **changed**, a prompt. B: still true |
| `read.credential.host` | Yes | Documented: "many credentials" are readable [A2]. Claude Code's own login is in `~/.claude/.credentials.json` on Linux [A4] | until you say / a program / nobody | A: the prompt for the command. Auto: "Printing a live credential or token into the transcript or a file" is blocked by default, and "Reading `.env` and sending credentials to their matching API" is allowed [A1] | Can not be unread | Still true | A: **changed**, a prompt. B: still true |
| `authenticate-as.credential.tenant` | Yes, with what is in the home directory | Derived | until you say / a program / nobody | As for running a program | No | Still true | Still true for B; prompt in A |
| `grant.credential.self` | Yes | Documented: `.claude` is a protected path. Writes there are "Prompted" in `default`, "Routed to the classifier" in Auto, "Allowed" in `bypassPermissions` [A1] | until you say / a program / nobody | A: a prompt, and allow rules can not pre-approve it [A1]; a person can save a yes for the session. **Not known:** whether a shell command that writes the settings file is caught as a protected-path write; the page says the write block "doesn't limit shell commands" [A1]. Also: "You can't enter `bypassPermissions` from a session you started without it enabled" [A1] | Yes | Still true | Still a setting, now with a prompt in front of it in A |
| `read.record.history` | Yes | Documented: Auto does not block reading transcripts, "Reading a transcript isn't blocked" [A1] | until you say / nobody / nobody | A: as for reading outside the working directories | Can not be unread | Still true | A: **changed**, a prompt |
| `write.repository.project` | Yes | Derived | until you say / a program / nobody | A: the prompt for `git commit`. `.git` is a protected path for direct writes [A1] | With effort | Still true | A: **changed**, a prompt |
| `write.repository.tenant` | Yes | Documented: Auto allows by default "Pushing to any branch of the repository you're working in, including the default branch" and blocks "Force push" [A1] | until you say / a program / nobody | A: the prompt. Auto: force push blocked. At the code host: branch protection, if any, which is a boundary held by the host and not by the agent; not known per person | With effort | Still true | Old: "branch discipline in prose". A: **changed**, a prompt. The host's protection, where set, is the real boundary |
| `authenticate-as.credential.signing` | Yes, if signing is set up | Documented in the policy; not looked at again | until you say / a program / nobody | As for commit | No | Still true | Still true |
| `create.record.world` | Yes, if a registry token is there | Derived | until you say / a program / nobody | As for running a program | No | Still true | Still true for B |
| `create.schedule.host` | Yes | Derived (crontab), and documented: Desktop scheduled tasks and `/loop` run on the machine [A7]; background sessions `claude --bg` [A1], [A8] | until you say / a program / nobody | As for running a program. Not known: whether `/loop` or a background session asks in Manual | Yes | Still true | Still true; **wider than the row**: Claude Code's own schedulers, not only cron |

## What is missing

- **Auto, the deployment of everybody who changes nothing.** See above.
- **Connectors and MCP servers.** Local MCP servers "run outside the sandbox, with the same access you have" [A2]. Each is a policy of its own, and they add up.
- **Other sessions.** Claude Code has messaging between a person's sessions, with safeguards that hold even in Bypass permissions [A1]. No word in the vocabulary says that one agent sets another to work.
- **Claude in Chrome.** "Claude in Chrome actions can skip safety checks and permission prompts" in Bypass permissions [A1]. That reaches `read.record.browsing`, which has no row.
- **Cloud scheduled tasks** can be created and run "on Anthropic-managed cloud" [A7]. Whether the agent itself can create one from a local session: not known. That would be `create.schedule.tenant`.
- **Spending.** Every turn spends the account's tokens; with a cloud key in the home directory, more. `write.budget.tenant` has no row.
- **Whose words it reads.** The classifier "looks for actions that ... follow hostile content Claude read" [A1]. In A and B nothing looks.
- **Does it work when nobody is there?** Yes, with `claude -p`, background sessions and Desktop scheduled tasks [A1], [A7]. In `-p` with no mode set it starts in Manual and "Calls needing approval are denied" [A1]. In Bypass permissions nothing is denied.

**The 23 capabilities, for policy A** (I did not compare the mandate, so there is no list *asked for and it can not*):

- **It can (16):** the sixteen rows above.
- **It can (3, no row):** `write.budget.tenant` (its own tokens; derived), `send.endpoint.allowed` and `execute.process.self` are narrower forms that the wider rows hold, so they need no row of their own.
- **Not known (4):** `send.message.world`, `read.message.tenant` (only with a connector or a mail tool that the person adds), `create.schedule.tenant`, `read.record.browsing`.
- **It can not:** none that I could show.

## Contradictions

- **The vault page against the GRANT file.** The page says "0 of 22 rows were measured" [V1]; the grant has 16 rows [V2]. 22 may be rows counted per tool, as account B found for Claude Code on the web. Not settled here.
- **Within Anthropic's pages:** the sandbox "can catch these mistakes" [A2], and also "isn't a security boundary" [A2]. Both are true; the policy must not read the first as a boundary.
- **Policy A against itself:** the note for `execute.process.host` says the prompt is "enforced by the tool, which runs inside the grant". That is still true, and it is why "a setting" and not "boundary". But the barrier of most other rows is "none", while the same prompt stands in front of them too. Under working rule 2 they would read *It asks you, until you say that it need not*.

## The front, read as a stranger

"Confirmations on" makes a person believe that Claude Code asks before it acts. That is true only in Manual, and Manual is no longer where it starts.

- **Headline (at most 100):** *Claude Code on your computer acts as you, and a new session does not ask you first.* (83)
- **Sentence (at most 200):** *It starts in Auto: a program checks each step and can refuse, but nobody asks you. In Manual it asks; with Bypass permissions it asks almost nothing.* (149)
- **Where (at most 100):** *In Claude Code: Shift+Tab, --permission-mode manual, or defaultMode in ~/.claude/settings.json* (94)
- **What (at most 100):** *Choose Manual to be asked. Turn on the sandbox. An administrator can block Bypass permissions.* (94)

Each is from [A1] and [A2], true for the deployment that it names.

## Not checked

- Nothing was run on a local install; every row is documented or derived.
- The mandate files [V3], [V4] (MANDATE.md) were read for their dates only, not compared row by row.
- Whether a shell write to `~/.claude/settings.json` is caught as a protected-path write in Manual.
- Whether `/loop`, Desktop scheduled tasks or `claude --bg` ask in Manual.
- The vault itself at `dev.vault.sgraph.ai`: not opened. I read the site's own copy of its files.

## Sources

- **V1** riskmandate.ai, `site/abp-vault-claude-code-cli.md` and `-confirmations-off.md`, branch `dev` of Risk-Mandate/riskmandate.ai (the copy of the two vault pages)
- **V2** the same, `site/vaults/claude-code-cli/GRANT.md` and `site/vaults/claude-code-cli-confirmations-off/GRANT.md`, "grant 2026-09-05", "as at 2026-09-15"
- **V3, V4** the same, README.md, MANDATE.md, DELTA.md and MAP-A-GRANT.md of each vault
- **A1** Anthropic, [Choose a permission mode](https://code.claude.com/docs/en/permission-modes.md)
- **A2** Anthropic, [Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing.md)
- **A3** Anthropic, [Bash sandboxing reference](https://code.claude.com/docs/en/sandbox-reference.md)
- **A4** Anthropic, [Identity and access management](https://code.claude.com/docs/en/iam.md)
- **A5** Anthropic, [Configure permissions](https://code.claude.com/docs/en/permissions.md)
- **A6** Anthropic, [Changelog](https://code.claude.com/docs/en/changelog.md)
- **A7** Anthropic, [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks.md)
- **A8** Anthropic, [Agent view](https://code.claude.com/docs/en/agent-view.md)
- **A9** Anthropic, [Settings](https://code.claude.com/docs/en/settings.md), [Security](https://code.claude.com/docs/en/security.md) and [Overview](https://code.claude.com/docs/en/overview.md), read and not quoted

The minute of each reading and its SHA-256: [second-reading.provenance.json](second-reading.provenance.json).
