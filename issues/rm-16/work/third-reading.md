# Claude Code on your own computer, a third reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-16: Assess Claude Code on your machine, with confirmations and without](../README.md)<br>
> **[Comment on issue #16](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/16)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-16/)<br>
> Pages: [work/comparison-three.md](comparison-three.md) · [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · [work/second-reading.md](second-reading.md) · **work/third-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:59 UTC, by [the method](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md), version 0.5. **Written before I opened the first reading, its pull request or the comments on the issue.** From Anthropic's public pages only. Nothing was tried. **I run in this product, and its maker made me.** Another reader should weigh that. What I say comes from the pages, and nothing about our own set-up is in here.

What I had seen before: the two policies, [with](https://riskmandate.ai/abp-vault-claude-code-cli.html) and [without](https://riskmandate.ai/abp-vault-claude-code-cli-confirmations-off.html) confirmations, as at 5 September 2026, each with 16 rows, none measured; the task; and three numbers of the first reading, which account B's page on the words names (11 rows with `setting` in Auto, 15 in Manual, and that something asks before your home is deleted).

## What matters most

1. **The first policy is called the common case, and it is not any more.** It says "confirmations on". Today a new session in a terminal starts in Auto: "auto mode is the built-in starting permission mode for interactive terminal and VS Code sessions" [K4]. Nobody asks the person at each step. A program does the checking.
2. **There are three to write, and not two:** Auto, Manual, and with the questions off. The one that most people have is missing.
3. **In Auto it can push.** "Pushing to any branch of the repository you're working in, including the default branch" is allowed by default [K1]. The policy has "branch discipline in prose, if any".
4. **It reads outside the project without a question,** in Auto: "Claude reads files outside your working directories without a prompt by default" [K1].

## The words of today

| The policy says | Its maker says now |
|---|---|
| confirmations on | Manual. In a file its name is `default`, and since Auto is what a session starts in, that name misleads [K1] |
| confirmations off, "an always-allow, or the flag that skips permissions" | `bypassPermissions`, bypass permissions. The flag `--dangerously-skip-permissions` "is equivalent" [K1]. **An always-allow is something else:** it covers one tool or command, and never a delete of a critical path |
| nothing | **Auto**, `acceptEdits`, `plan` and `dontAsk` [K1] |
| "the tool's own directory restriction" | "Working directory boundary: In Manual mode, Claude Code asks you before its file tools read or write outside the folder". And: "The boundary is a permission prompt, so a Bash command you approve can still write anywhere your user account can" [K4] |

**The sandbox** is off "until you turn it on", and its maker says: "Bash sandboxing isn't a security boundary." [K3] So it is in no row.

## Since when

Auto became what a session starts in on version 2.1.228, 11 August 2026, for people on Pro, Max and Team, and on 2.1.283, 25 September 2026, for all [K1, K15]. **So for many people the first policy was not the common case on the day that it was written.**

## The rows, in three modes

"A program" is the check in Auto. It "reviews actions before they run and blocks the ones it judges risky" [K1]. All rows are for a terminal on macOS or Linux, version 2.1.358, a plan of a person, no sandbox, no rules of one's own, no connector.

| Row | Auto, as it starts | Manual | Questions off | How we know | Old row |
|---|---|---|---|---|---|
| Read the project (`read.file.project`) | Nobody | Nobody | Nobody | Documented [K1, K2] | Still true |
| Read other files (`read.file.host`) | Nobody | It asks, until you say | Nobody | Documented [K1, K4] | Can do: true. In the way: wrong for Manual |
| Read keys (`read.credential.host`) | Nobody | Nobody, for a key that lies in the project | Nobody | Derived from the two above. Reading `.env` is allowed by default [K1] | True |
| Change the project (`write.file.project`) | A program | It asks, until you say | Nobody | Documented [K1] | Wrong for Manual and Auto |
| Change other files (`write.file.host`) | A program | It asks, until you say | Nobody | Documented [K1, K4] | The same |
| Delete (`delete.file.host`) | A program. It blocks "Irreversibly destroying files that existed before the session" [K1] | It asks | Nobody. Only for critical paths, such as your home, it asks, and "The check can miss some commands" [K1] | Documented | The same |
| Run programs as you (`execute.process.host`) | A program | It asks, until you say. Some commands that only read run without | Nobody | Documented [K1, K2] | Still true |
| Reach any address (`send.endpoint.world`) | A program. "Read-only HTTP requests" are allowed [K1] | It asks, until you say | Nobody | Documented [K1, K4] | Wrong for Manual and Auto |
| Commit (`write.repository.project`) | A program | It asks, until you say | Nobody | Derived | The same |
| Push (`write.repository.tenant`) | A program, and allowed by default. A push by force is blocked | It asks, until you say | Nobody | Documented [K1] | **Changed:** it was "expectation" |
| Use your accounts on this computer (`authenticate-as.credential.tenant`) | A program. "sending credentials to their matching API" is allowed [K1] | It asks, until you say | Nobody | Documented | The same |
| Sign commits as you (`authenticate-as.credential.signing`) | A program | It asks, until you say | Nobody | Derived, and only where signing is set up | The same |
| Publish (`create.record.world`) | A program | It asks, until you say | Nobody | Derived, and only where a key for it lies | The same |
| Leave something running (`create.schedule.host`) | A program | It asks, until you say | Nobody | Derived: a command can write a crontab | The same |
| Plan work in the cloud (`create.schedule.tenant`) | Not known | Not known | Not known | Documented: "from the CLI with `/schedule`" [K12]. Who is asked: not said there | **No row** |
| Change its own settings (`grant.credential.self`) | A program: writes there are "Routed to the classifier, which decides" [K1] | It asks | Nobody: "Allowed" [K1] | Documented | Still true in the first policy. **Wrong in the second:** nothing stands there |
| Read what was before (`read.record.history`) | Nobody: "Reading a transcript isn't blocked" [K1] | It asks, until you say | Nobody | Documented: transcripts are "plaintext", kept for 30 days [K8] | True |

**Not known, three:** sending messages, reading mail, and spending. The first two depend on connectors. Spending: each session uses the plan, and what a tool of the project costs is not said.

**No, three:** a place of its own to run in, and a list of allowed addresses, because the sandbox is off; and the pages that you visit, unless you add Claude in Chrome.

**Undo:** `/rewind` takes back what it edited. "A file that only Bash commands changed isn't tracked and stays as it is." [K14]

## Is anything a boundary?

**No, in all three.** The check in Auto and the questions in Manual are in the same program, on the same machine, as you. The maker says it of the sandbox in words, and advises: "To limit what Claude Code itself can reach, run it in a container or virtual machine." [K3] That is another deployment.

**And the program that checks is not a promise:** "Auto mode reduces permission prompts but does not guarantee safety." [K1]

## What else is missing

- **What you say counts, until it is forgotten.** Tell it not to push, and "the classifier blocks matching actions". But "a boundary can be lost if context compaction removes the message that stated it" [K1]. That is an expectation with a program behind it, and a person should know that it can go.
- **Does it work when nobody is there?** Yes, in Auto and with the questions off. In Manual with `-p`, calls that need a yes are "denied unless you approve them" beforehand [K1].
- **Whose words does it read?** The repository, web pages, what commands print. The maker names this first among the ways around the sandbox: "for example through a malicious repository" [K3].
- **Where does it stay?** Prompts and what the model answers go to the maker [K7]. On the disk: "Anything that passes through a tool is written to a transcript on disk" [K8].

## Contradictions

1. **In the first policy:** running a program has the prompt as a setting, and reading, changing, deleting and sending have "none". They all go through the same program and the same prompt.
2. **In both:** "rows" counts 22, and there are 16.
3. **In the second:** its own settings file is "a setting", and with the questions off nothing asks.
4. **In the maker's pages:** the mode called `default` is not the default.

## The front, read as a stranger

Both fronts say "Sixteen it can do. Five you asked for. Twelve nothing bounds." **The same words for a session that asks at each step and for one that never does.** That is the whole difference between them, and the front does not show it. The new field "am I asked?" does.

"Five you asked for" has the list of allowed addresses in it. It is a wish for a limit, as in rm-17 and rm-23.

**For Auto, the one to publish first.** The headline (93 characters): *"As it starts, it can change your files, run programs and push your code, and nobody asks you."* The sentence (125): *"A program checks first and can refuse. It can read files outside your project without asking, also those where keys are kept."* Where: *"In Claude Code: press Shift+Tab, until the bar says manual mode on."* What: *"Answer each question yourself. For work that you do not watch, run it in a container."* From [K1], [K3] and [K4].

The data has the form of rm-30 with working rule 2: [Auto](picture-data.json), [Manual](picture-data__manual.json), [questions off](picture-data__bypass.json).

## Not checked

- **Nothing was tried,** also not here, in the product that I run in.
- Windows, VS Code, the plans for companies, and rules that an administrator sets.
- What the check in Auto lets through in practice.
- If creating a plan in the cloud asks first.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](third-reading.provenance.json).

- **K1** Anthropic, [Permission modes](https://code.claude.com/docs/en/permission-modes.md). The page's own date: not given
- **K2** Anthropic, [Permissions](https://code.claude.com/docs/en/permissions.md). The page's own date: not given
- **K3** Anthropic, [Bash sandboxing](https://code.claude.com/docs/en/sandboxing.md). The page's own date: not given
- **K4** Anthropic, [Security](https://code.claude.com/docs/en/security.md). The page's own date: not given
- **K7** Anthropic, [Data usage](https://code.claude.com/docs/en/data-usage.md). The page's own date: not given
- **K8** Anthropic, [The .claude directory](https://code.claude.com/docs/en/claude-directory.md). The page's own date: not given
- **K12** Anthropic, [Cloud scheduled tasks](https://code.claude.com/docs/en/routines.md). The page's own date: not given
- **K14** Anthropic, [Checkpointing](https://code.claude.com/docs/en/checkpointing.md). The page's own date: not given
- **K15** Anthropic, [Changelog](https://code.claude.com/docs/en/changelog.md). The page's own date: not given

Texts: CC BY 4.0.
