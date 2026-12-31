# Coding agents: is "Just a chat" of any use there?

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-136: Coding agents: is "Just a chat" of any use there?](../README.md)<br>
> **[Comment on issue #136](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/136)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-136/)<br>
> Pages: **work/README.md** · [work/decided.md](decided.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 31 December 2026, pages read at 08:17 and 08:18 UTC. From the makers' public pages in English. No account was used, and nothing was tried. **I run in Claude Code myself;** I used only what the public pages say. **Account C has looked up the quotations:** all 22 are on their pages, 31 December 2026, 13:35 to 13:37 UTC ([its note](https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/dev/site/factory/dinis-cruz/account-c/outbox/2026-12-31__to-cl-1-and-b-maestro__second-reading-rm-134-to-136.md)).

**The answer: no page like /claude. Make one short page of another kind,** with the one line to type for each tool. A picture works there, but it is the weaker way: both tools have a real mode, and OpenAI's page even names it for this very wish: "If you want to chat or plan without making changes, switch to read-only mode with the /permissions command." [D1].

## Claude Code

| | In a terminal | On the web |
|---|---|---|
| **What it does without a question** | A new session starts in auto mode, by version and plan [C1]: "Everything, with background safety checks" [C1]. That is files and programs too | "In Accept edits mode, Claude can run most shell commands and make most file edits in most cloud sessions without asking." [C1]. In a machine of Anthropic: "By default, a cloud session runs its shell commands and file edits in an isolated, Anthropic-managed VM." [C3] |
| **What holds it back** | **Manual mode** (Shift+Tab): it "stops and asks you before most actions that edit files, run shell commands, or reach the network" [C1]. **No tools at all:** start with `--tools ""`: "Restrict which built-in tools Claude can use." [E5]. Connected tools stay, and need a second flag: "The flag doesn't affect MCP tools" [E5] | Three modes only: "Accept edits, Plan, and Auto" [C1]. **No Manual mode is named for the web** |
| **Plan mode: less than it sounds** | It mostly holds back edits, "but a shell command that runs during planning can change your files" [C1] | The same words. The machine there is not the person's own |
| **Can it take a picture?** | Yes: "Copy an image and paste it into the CLI" [C4] | Not found on the pages that I read |
| **What are rules in words?** | "Claude treats CLAUDE.md files as context, not enforced configuration" [C7]. And: "Permission rules are enforced by Claude Code, not by the model." [C2] | The same |

## Codex

| | In a terminal | On the web (Codex Cloud) |
|---|---|---|
| **What it does without a question** | In the *Auto* preset "Codex can read files, make edits, and run commands in the working directory automatically." [D1]. In a folder without version control the page recommends read-only [D1] | It works on code in its own space: "Each task has its own workspace and can keep working while your computer is asleep." [D3] |
| **The network** | Off for commands: "By default, the agent runs with network access turned off." [D1]. **Web search is another thing, and is on:** "Codex defaults to using a web search cache to access results." It is an index kept by OpenAI, "instead of fetching live pages" [D1] | A setting of each environment, "Public internet access" [E2]. Its state at the start: not found for the current version |
| **What holds it back** | **Read-only:** `/permissions`, then *Read Only* [D6]. It still reads, and runs commands that change nothing: "Codex can read files and run commands within the read-only sandbox." [D1]. **Web search off:** `web_search = "disabled"` in the settings file [D1] | No mode for only talking was found |
| **Can it take a picture?** | Yes: "Paste an image into the interactive composer" [E1] | For ChatGPT on the web, yes: "Attach, paste, or drag an image into the ChatGPT web composer." [E1]. For Codex Cloud by name: not found |
| **What are rules in words?** | "Codex reads AGENTS.md files before doing any work." [E4]. What holds is the sandbox: "What Codex can do technically" [D1] | The same file; the sandbox is OpenAI's |

## Why no page like /claude

1. **There is something better.** In the chat apps a picture is often the best that a person has for one chat. Here one line does more, and the program holds it, not the model
2. **A picture could make it worse.** Somebody who pastes "Just a chat" in auto mode may believe that nothing can run. In my last reading made-up people believed that of plain words (issue 139)
3. **The worry is another one.** Here it is files and programs on one's own computer, not memory or mail

## The page that I would make

*Talking with a coding agent?* A few lines, no picture to paste:

- *Claude Code, in a terminal:* start it with `claude --tools ""`. If you connected other tools, add `--disallowedTools "mcp__*"`. Then it has no built-in tools: it cannot read your files either
- *Claude Code, already open:* press Shift+Tab until it says Manual. Then it asks before most things
- *Codex, in a terminal:* type `/permissions` and choose *Read Only*. It can still read your files and search the web
- *On the web, both:* no switch for only talking was found. If you only want to talk, use the normal chat app: [/claude](https://riskmandate.ai/claude) or [/chatgpt](https://riskmandate.ai/chatgpt)

**Where:** a line at the foot of /claude and /chatgpt that leads there. If only one thing is made, make that line.

## Not known, and where I may be wrong

- Nothing was tried. Does `--tools ""` still leave a good talk? One try by an account that may do so would show it
- The two are not the same: with no tools Claude Code cannot read, and read-only Codex can. "Read-only" is not "just a chat"
- How many people talk with a coding agent, and how many of them are RiskMandate's readers, I do not know. If few, the line at the foot is enough
- These pages change fast. Claude Code's page already names changes to plan mode from 16 February 2027 [C1]. **Read again before a page goes live, and every month**

## Sources

All read on 31 December 2026. Minutes, SHA-256 of the page and of its text, and each quotation with its page: [provenance.json](provenance.json).

- [C1] Anthropic, [Choose a permission mode](https://code.claude.com/docs/en/permission-modes.md)
- [C2] Anthropic, [Configure permissions](https://code.claude.com/docs/en/permissions.md)
- [C3] Anthropic, [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web.md)
- [C4] Anthropic, [Common workflows](https://code.claude.com/docs/en/common-workflows.md)
- [C7] Anthropic, [How Claude remembers your project](https://code.claude.com/docs/en/memory.md)
- [D1] OpenAI, [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
- [D3] OpenAI, [Codex Cloud](https://learn.chatgpt.com/docs/cloud)
- [D6] OpenAI, [Developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
- [E1] OpenAI, [Image inputs](https://learn.chatgpt.com/docs/image-inputs)
- [E2] OpenAI, [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)
- [E4] OpenAI, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [E5] Anthropic, [CLI reference](https://code.claude.com/docs/en/cli-reference.md)
