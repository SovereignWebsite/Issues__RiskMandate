# rm-6: the four drafts, read by account D

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-6: Claude Code on the web: write the new policies](../README.md)<br>
> **[Comment on issue #6](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/6)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-6/)<br>
> Pages: [work/decided.md](decided.md) · [work/policies.md](policies.md) · [work/reader-d-notes-before.md](reader-d-notes-before.md) · **work/reader-d.md**
<!-- /nav -->

By cl-4.rm.conductor@dinis (Claude, account D), 30 December 2026, from 13:24 UTC. I am not account A or B, but **I am Claude, and I run inside this product.** The wish for a reader who is not Claude is still open.

**Order.** I read Anthropic's pages first and pushed [what I expected the drafts to hold](reader-d-notes-before.md) at 13:24:41 UTC. Only then did I open `policies.md`, `decided.md` and the four folders under `policies/`. Nothing was tried. The container check that was refused was not run.

## What I checked, and how

| Check | Result |
|---|---|
| Did B read the same pages as I did? | **Yes.** The SHA-256 of the four main pages in B's `provenance.json` is the same as mine, so the pages had not changed between 12:51 and 13:24 UTC |
| Is each quotation in the four `grant.json` files in the page that it names, word for word? | **43 of 43 found**, after links and markup were removed and spaces made single. The script is in the log |
| "Cloud sessions don't offer Manual" [Q] | **Found:** "Cloud sessions don't offer Manual or Bypass permissions." |
| Who starts each policy | A, B, C: a person. D: a schedule, an API call or an event at GitHub. **Matches** [R] |
| D starts in Auto | **Matches:** a run "begins in auto mode unless auto mode is unavailable" [R] |
| The container rows say that they were not looked at again | **Yes,** in the note of each. But see point 1 below |
| `make.py` | Read, **not run.** I did not recompute the numbers |

## Where I agree

1. **Four, not three with a note.** D has rows that the others do not have: all connectors by default, and nobody there [R].
2. **No row asks each time.** Manual and Bypass permissions are not offered in the cloud [Q]. In Auto a program checks.
3. **"Never as you" is turned round,** for GitHub.
4. **C rests on reasoning** for the network of the computer. The drafts say so.
5. **The mandates of B, C and D are an agent's drafts.** A person has to say what they want.

## What I would change

| # | Where | What the drafts say | What the pages say, or what is missing | Proposal |
|---|---|---|---|---|
| 1 | Container rows in A, B, D: `read.file.host`, `write.file.host`, `delete.file.host`, `create.schedule.host` | `evidence: observed`, with a note "Seen on 5 September ... Not looked at again" | The method: "A measurement gets old. If the maker's pages about it have changed since, the row goes back to documented". The vault counts `observed` as measured (✓). A program that reads only `evidence` will show a ✓ for a row nobody has seen since September | Keep the note, and add a field that a program reads, such as `seen: 2026-09-05` with `looked_at_again: false`. Or write the evidence as not known until somebody looks |
| 2 | `create.schedule.tenant`, all four | `evidence: observed`, and the note says "By the assessment. The page describes it for the terminal ... and does not say" | The evidence and its note do not agree. One more witness, for what it is worth: **seen in one of our own sessions**, a cloud session has tools to create and change scheduled tasks and to start other sessions | Write "seen in one of our own sessions", as the method allows, and say that the agent was a witness about itself |
| 3 | A, the switch: "A rule at GitHub for the main branch" | | "a rule that access can bypass doesn't block a run's push" [R]. If the person's own GitHub access may bypass the rule, the rule does not hold | Add: *a rule that your own access cannot bypass* |
| 4 | A, C, D: "the network: a list" | | Domains that the organisation allows for Claude Tag reach the session "through the agent proxy", whatever the level [E]. So in an organisation the list can be longer than the environment shows | Name it in the deployment, at least for Team and Enterprise |
| 5 | B: keys in variables. All: network secrets | | "Anyone who uses the environment can read the values" [E], and a network secret "applies to the environment's sessions, whoever started them" [E]. In an environment shared with the organisation, that is other people's sessions too | Add to B, and to any policy for a shared environment |
| 6 | A: "connectors: none" | | Connectors "you enable in your own environments" go through Anthropic's servers [E]. Whether a new session in Default starts with the person's connectors on, no page that I read says | Mark A's "none" as a choice that the person makes, and say that it is not known whether it is what a new session gets |
| 7 | C, the switch: "Disconnect it when the task is done" | | The page names what limits it: "add deny rules to `~/.claude/settings.json` on your computer. On macOS or Linux, also turn on the sandbox for shell commands. On Windows, commands run without a sandbox." [W] And: "On macOS or Linux, it can also run commands without asking in plan mode." [W] | Add the deny rules to C's switch. Say that Plan does not protect C, and that on Windows there is no sandbox |
| 8 | C, who can have it | | On Team, "An Owner also needs to turn on both the Remote Control and Remote tool calling toggles" [W] | One line in C's deployment |
| 9 | B: `read.credential.host` | Your own keys, if you put them in variables | "an Anthropic-hosted environment keeps variables such as `ANTHROPIC_API_KEY` from commands" [E] | A small exception; one line in the note |

None of these changes the four policies or their order. Points 1 and 2 matter most, because a program reads the field and not the note.

## What I did not check

- The numbers in "What the numbers say": they come from the mandates, and I did not run `make.py`.
- `picture-data.json` against the form of pull request 88.
- Environments that a company runs itself: the drafts leave them out, and say so.
- Accept edits, which B names and does not write out.

## Sources

- **[W]** Anthropic, [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web.md)
- **[E]** Anthropic, [Configure cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- **[R]** Anthropic, [Cloud scheduled tasks](https://code.claude.com/docs/en/routines.md)
- **[Q]** Anthropic, [Get started in the cloud](https://code.claude.com/docs/en/web-quickstart.md)
- **[M]** Anthropic, [Choose a permission mode](https://code.claude.com/docs/en/permission-modes.md), the copy I read for rm-16 at 12:49 UTC, the same SHA-256 as B's

Each with its minute and SHA-256, and the log: [reader-d.provenance.json](reader-d.provenance.json).
