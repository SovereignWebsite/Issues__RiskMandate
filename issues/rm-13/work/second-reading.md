# Dropbox's MCP server, a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-13: Assess Dropbox MCP server](../README.md)<br>
> **[Comment on issue #13](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/13)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-13/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:23 UTC, by [method 0.3](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading or its pull request.** From the makers' pages only. No account was connected, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-dropbox-mcp.html), as at 15 September 2026, with 5 rows, and the finding that its five boundaries name permissions.

## What matters most

1. **Nothing that the policy calls a boundary stops anything.** All five name the permission that lets the agent do it.
2. **It can do more than the policy says.** Dropbox's page of 30 September lists 6 more tools, and tools for Dropbox Sign and Paper. The agent can send a document to other people for signature, put a whole folder back to an earlier day, and read what was done in the account.
3. **Whether Claude asks first depends on the mode.** In Auto, a tool at "Needs approval" can run without asking.
4. **Dropbox's own pages disagree on who can open a link that it makes.** Left open, below.

## The deployment

**A, this reading:** the server https://mcp.dropbox.com/mcp, added to Claude on the web as a custom connector, on a Pro, Max or Ultra plan, in Auto, with each tool as it comes. Dropbox calls the server a beta [D1].

What changes a row, so that the policy has to name it: the client (Paper tools work only in some), the mode, the permission of each tool, a Dropbox Sign account, and a Dropbox team whose admin has blocked the app.

**B, another deployment, not read here:** the Dropbox connector in Claude's own directory. It has another address, `https://mcp.dropbox.com/claude_app_mcp`, and 19 tools in its list, with none for Sign, for restoring or for activity [A2]. **Most people who add Dropbox to Claude would get B and not A.** It needs a policy of its own, and I would make that picture first.

## The rows

| Row | Can it today? | How we know | What stands in the way today | Undo, and shown to somebody | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Read files (`read.file.host`) | Yes. Search by content, read text up to 5 MB, a link for the original file, text of audio and video | Documented: "Extract text from PDFs, Word documents, and other text representable files." [D1] | A setting: the permission of the tool. In Auto it can run without asking | What was read can not be unread. It goes to Claude | Still true, with more ways | **Wrong:** a permission |
| Change files (`write.file.host`) | Yes. Create, copy, move, and put an old version over a file | Documented: "Can recreate a deleted file or replace an existing file at the destination path." [D1] | The same setting | Mostly, inside the recovery period | **Changed:** also a whole folder, "by rewinding changes made to the folder and its subfolders" [D1] | **Wrong** |
| Delete files (`delete.file.host`) | Yes, to Deleted files | Documented: "Files aren’t deleted permanently." [D1] | The same setting. A tool that its connector marks as destructive is checked even when always allowed [A1]. Whether Dropbox marks it is not known | For 30, 180 or 365 days, by plan [D4]. After that, no | Still true | **Wrong** |
| Put something out for others (`create.record.world`) | Yes: links, and requests that let others upload | Documented: "Create a Dropbox shared link for a file or folder, with the option to invite up to 25 viewers by email at the same time." [D1] | The same setting. Who can open the link: see the contradiction | The link can be taken away. What somebody saw, not | Still true | **Wrong** |
| Send to people (`send.message.world`) | Yes, with a Dropbox Sign account: requests to sign, and reminders. And the invitations above | Documented: "Send a document for signature" [D1] | A setting. Dropbox says: "You’ll need to review and confirm certain actions before they’re completed, including sending signature requests, sending reminders, and canceling requests." [D15] Who makes sure of that, Dropbox or the client, it does not say | A request can be cancelled while it waits. A mail that was sent, not | **No row.** The policy misses it | |
| Act as you (`authenticate-as.credential.tenant`) | Yes: "All actions use your authenticated Dropbox account." It is said of the Paper tools [D1] | Documented | Nothing. The sign-in is the permission itself | Others see you, and not an agent. If they can tell: not known | Still true | **Wrong** |
| Read what was done (`read.record.history`) | Yes: "View file and folder activity, including edits, deletions, moves, renames, and restores." [D1] | Documented | The same setting | Can not be unread | **No row** | |
| Read passwords in files (`read.credential.host`) | Yes, if a file has one | Derived from the first row. No page says it | The same setting | Can not be unread | **No row** | |

**The other 15 capabilities.** Thirteen: no, because no tool in the list does it, and what Claude itself can do is another policy. Two are not known: `create.schedule.tenant` (Claude can run on a schedule with connected tools [A6]; whether it can make such a task by itself was not looked at) and `write.budget.tenant` (whether a signature request uses up something that is paid for).

## The open questions of September

| Question | Now |
|---|---|
| Who can open a link that it makes? | **Not settled,** and now with two answers from Dropbox. Below |
| How long can a deleted file come back? | **Settled:** 30 days on Basic, Plus and Family; 180 on Professional, Essentials, Standard and Business; 365 on Advanced, Business Plus, Enterprise and Education [D4]. Some earlier: "Certain files may be permanently deleted earlier, if they’re subject to a data disposition policy." |
| Can a team's admin block it? | **Settled, yes,** all apps or one [D6]. "Blocking apps doesn’t disconnect team members who are already connected to an app." What is set at the start: not said |
| Can it change what is in a file? | **In part.** It can put an older version over a file. For new content the tool says "Create a new text-oriented file" [D1]. If that can replace a file with the same name: not said |

## What is missing in the policy

- **Six tools:** ListFileRevisions, RestoreFileRevision, ListRestoreEvents, RestoreFolder, GetTranscript, GetMarkdown. And the tools for Sign and Paper, which the page describes without their names.
- **Paper:** "Paper tools currently work with Claude Code, Cursor, and Codex." [D1] There the agent can also edit, comment and delete content. That is another deployment.
- **It can work when nobody is there.** "Scheduled tasks have access to the same capabilities as regular Cowork tasks, including connected tools, skills, and installed plugins." [A6]
- **It reads what strangers write.** Shared files, and files that come in by a file request. Anthropic warns of hidden instructions in servers [A5], and not in files. That a file can carry one too is my own remark, and no page of Dropbox that I read says it.
- **Where what it read stays:** not known. The pages that I read do not say it for this connector.

## Contradictions

1. **Who can open the link.** Dropbox's page on Claude: "Recipients must request access before they can view the content." [D9] Dropbox's page for programmers: "If no settings are given then the default visibility is RequestedVisibility.public", and that team and folder settings can change the result [D13]. The first is about deployment B. The page of this server says nothing about it. **Left open.**
2. **The permissions and the tools.** The page asks for eight permissions, and none of them is about Sign [D1]. So either Sign needs another one, or the list is not complete.
3. **In the policy:** it says that Copy can recreate a deleted file. Today that sentence belongs to RestoreFileRevision.
4. **In the policy:** "there is no folder-scoped variant". The page tells you to choose Full Dropbox [D1]. Dropbox has apps that see only one folder [D3]. Whether this server works with one: not known.

## The front, read as a stranger

It says that nothing without a boundary is left: 5 things, 1 asked for, 4 not, and all behind a boundary. A stranger believes that something stops it. **That is not true today.**

**The sentence that matters** (192 characters): *"Claude can delete, move and replace files in your whole Dropbox, and make links to them. In Auto, where new conversations usually start, it may not ask first, unless a check flags it as risky."* From [D1] and [A1]. "Whole Dropbox" is what the setup asks for: "Access type: Full Dropbox".

**The switch** (148 characters): *"In Claude: Customize, Connectors, Dropbox MCP, Permissions. Set Delete, Move, Copy, RestoreFolder and CreateSharedLink to Always ask, or to Blocked."* From [A1]. "Not every account has **Always ask**." Blocked is there for everybody in the table of that page.

**To take it all back:** dropbox.com, Settings, Apps, Disconnect [D16].

[The data for the picture](picture-data.json). It passes the check of rm-30, and the names of the tools of Sign are not in it, because the page does not give them.

## Not checked

- Nothing was seen in the product: the consent screen, the permissions that each tool starts with, and if Dropbox marks Delete as destructive.
- ChatGPT, Cursor, Codex and Claude Code. Dropbox says that ChatGPT "will request your permission before making any changes to your data" [D17]. OpenAI's own pages were not read.
- "Always ask" is described for connectors in general, and not for this one.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **D1** Dropbox, [How to connect the Dropbox remote MCP server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server). The page's own date: 2026-09-30
- **D3** Dropbox, [OAuth guide](https://docs.dropboxapi.com/dropbox-api/docs/oauth). The page's own date: not given
- **D4** Dropbox, [Recover deleted files and folders](https://help.dropbox.com/delete-restore/recover-deleted-files-folders). The page's own date: 2026-12-11
- **D6** Dropbox, [How to manage apps for your Dropbox team](https://help.dropbox.com/integrations/app-integrations). The page's own date: 2025-10-22
- **D9** Dropbox, [Connect Dropbox to Claude](https://help.dropbox.com/integrations/connect-dropbox-to-claude). The page's own date: 2026-12-17
- **D13** Dropbox, [create_shared_link_with_settings](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/sharing/create-shared-link-with-settings). The page's own date: 2026-12-17
- **D15** Dropbox, [Use Dropbox Sign with Dropbox MCP remote server](https://help.dropbox.com/integrations/dropbox-sign-mcp-remote-server). The page's own date: 2026-10-27
- **D16** Dropbox, [Third-party apps](https://help.dropbox.com/integrations/third-party-apps). The page's own date: 2025-08-29
- **D17** Dropbox, [Connect Dropbox to ChatGPT](https://help.dropbox.com/integrations/chatGPT-app). The page's own date: 2026-12-10
- **A1** Anthropic, [Use Cowork safely](https://claude.com/docs/cowork/safety.md). The page's own date: not given
- **A2** Anthropic, [Dropbox plugin, in the marketplace of Claude](https://claude.com/marketplace/plugins/dropbox-connector). The page's own date: not given
- **A3** Anthropic, [Use connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities). The page's own date: "Updated over a week ago"
- **A5** Anthropic, [Custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp). The page's own date: "Updated over a week ago"
- **A6** Anthropic, [Scheduled tasks in Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork). The page's own date: "Updated over 2 weeks ago"
- **A7** Anthropic, [Use interactive connectors](https://claude.com/docs/connectors/interactive). The page's own date: not given

Texts: CC BY 4.0.
