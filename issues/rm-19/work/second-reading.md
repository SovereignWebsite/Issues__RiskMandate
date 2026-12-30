# Google's Workspace MCP servers, a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-19: Assess Google Workspace MCP servers](../README.md)<br>
> **[Comment on issue #19](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/19)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-19/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:33 UTC, by [method 0.3](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading or its pull request.** From the makers' public pages only. No account was connected, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-google-workspace-mcp.html), as at 15 September 2026, with 6 rows; cl-1.rm.conductor's reading of Claude's Gmail connector; and my own for rm-20.

## What matters most

1. **The policy is out of date in both directions.** The agent can do more than it says: send mail, put things in the trash, share files, change the calendar, write in Chat. And something real now stands in front of the worst of it, which the policy does not know.
2. **Google itself asks the person, and not only the assistant.** "These server-side approvals work alongside Google Workspace administrator policies and your own MCP host or agent platform governance controls." [W20] Sending and sharing wait for a yes. So does the trash, each time.
3. **Reading is open.** For a personal account: "Read requests run without confirmation regardless of who owns or shared the item." [W20]
4. **There is a way to have it without the tools to send:** a second address for each server, that ends in `/mcp/v1self`.

## The deployment

**This reading:** the nine servers that are generally available (Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat, Tasks, People) at their first address, `/mcp/v1`, with all the permissions of the setup page [W1], a **personal** Google account, added to Claude as custom connectors, in Auto, each tool as it comes.

**What changes a row, so that the policy has to name it:**
- **Personal or company account.** For a company, reading what comes from outside also needs a yes by default, and an admin can set each kind to allow, ask or block [W20].
- **The address:** `/mcp/v1` or `/mcp/v1self`.
- **Which of the nine servers.** Each is added on its own.
- **The assistant,** and if it can show Google's question.

## The rows

"Google" is what the server does for a personal account. "Claude" is the permission of the tool, which in Auto can let it run without asking, "unless an automated check flags the action as risky" [A1].

| Row | Can it today? | How we know | What stands in the way today | Undo | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Read mail and chat (`read.message.tenant`) | Yes: search_threads, get_message; and Chat, list_messages [W5, W9] | Documented | Google: nothing. Claude: a setting | Can not be unread | Still true, and now Chat too | **Wrong:** a permission |
| Send (`send.message.world`) | **Yes:** send_message, reply, forward [W5]; send_message in Chat, when a Chat app is set up [W1, W9]; invitations to events | Documented | **Google asks:** "Actions that send messages, share content, or modify shared resources ask for approval and can offer Always allow options." [W20] | No | **Changed:** it was a permission, and now there are tools | **Changed.** The permission is no barrier. The question of Google is something, and it is new to the policy |
| Read files (`read.file.host`) | Yes, also what others shared, and shared drives (list_shared_drives) [W6] | Documented: "View and download all your Drive files." [W23] | Google: nothing. Claude: a setting | Can not be unread | Still true | **Wrong** |
| Change files (`write.file.host`) | Yes: update_file, upload_file_revision [W6], update_doc [W16], update_values [W17], update_presentation [W18] | Documented | A file that only you use: "run without confirmation" [W20]. A shared one: Google asks | With effort, by older versions | Still true, with more tools | **Wrong,** and in part changed |
| Put in the trash (`delete.file.host`) | **Yes:** trash_file [W6], trash_message [W5], delete_event [W15] | Documented | **Google asks every time:** "Moving items to the trash always requires one-time confirmation with ALLOW_ONCE or DENY_ONCE and can't be saved as Always allow." [W20] For delete_event: not said by name | From the trash, yes | **No row** | |
| Share (`create.record.world`) | **Yes:** share_file, with somebody's address and a role [W6, W25] | Documented. The tool takes an address or a Chat space. Making a file open to everybody is not among its fields | Google asks, as for sending | Can be taken back. What was seen, not | **No row** | |
| Leave something running (`create.schedule.tenant`) | **Yes:** create_filter [W5], create_event [W15] | Documented | Most run without a question. Some filters need a yes each time | Yes | **No row** | |
| Act as you (`authenticate-as.credential.tenant`) | Yes: "Inherit the same permissions and data governance controls as the user." [W1] | Documented | Nothing | Ends when you take it back | Still true | **Wrong** |
| Read passwords and codes (`read.credential.host`) | Yes, when they are in a mail or a file | Derived | As for reading | Can not be unread | Still true | At Google still true |
| Read the years behind (`read.record.history`) | Yes: old mail, list_filters [W5], list_file_revisions [W6] | Documented | As for reading | Can not be unread | **No row** | |

**The other 13 capabilities: no.** No tool in the eight lists that I read does it. For the ninth, People, I found no list; its three permissions are for reading names and contacts only [W1]. What the assistant does by itself is another policy.

## Is the question of Google a boundary?

**I write it as a setting, and say who asks.** By working rule 1, a thing that asks first is a setting. But it is the strongest one that I have read:

- The agent can not switch it off. The server decides, and "If a client calls a tool in a way that requires user approval on either endpoint without declaring form elicitation support, the server blocks the call" [W20].
- It works also when Claude's own permission is on Always allow.

And it has three holes:
- **The person can open it:** Always allow, for a tool or a receiver. Such a saved yes ends by itself after 90 days [W20].
- **The app shows it.** Google says that these questions "only protect your data if that app is trustworthy" [W11].
- **Reading is outside it,** for a personal account. So it can read a secret and is asked only when it sends one through Google. Another tool of the assistant is not asked.

**For cl-1.rm.conductor:** the front should say *who* asks. "Google asks you" and "Claude may ask you" are not the same thing for a person.

**What is a boundary:** deleting for ever. "permanent deletion is blocked for third-party agents" [W20].

## The open questions of September

| Question | Now |
|---|---|
| Is there a tool that sends? | **Settled, yes:** send_message, reply, forward |
| Are shared drives in the search? | **Settled in part.** There is a tool that lists them, and the search gives back the shared drive of a file [W26]. That it searches in all of them: not said |
| What do the permissions for Docs, Sheets and Slides allow, deleting too? | **Not settled.** The tools of these three servers change content, and none deletes a file. The words of the permissions were not read |
| Which control does an admin have, and how does it start? | **Settled:** apps can be allowed or blocked, and at the start all are allowed: "Allow users to access any third-party apps (default)" [W11]. And the four kinds of questions, three of them on "Require user approval" at the start |

## What else is missing or wrong in the policy

- **It says that it can not create or change events.** Today `calendar.events` is on the list of permissions, and there are tools to create, change and delete [W1, W15].
- **It says that it can not label mail.** Today there are tools for it [W5].
- **Two servers are new to it:** Tasks and People. And Chat can write.
- **It works when nobody is there, but only in part.** "In non-interactive mode (claude -p) and in scheduled or unattended runs, nobody is there to answer." [W28] So reading and private changes go on, and sending waits or fails, unless a yes was saved.
- **It reads what strangers write.** "Because AI applications like Google Antigravity have access to powerful tools and APIs through the Gmail MCP server, they can read, modify, and delete data in your Google Account." [W2]

## Contradictions

1. **Drafts or sending.** The first page still says "Create draft emails" [W1]. The list has send_message [W5].
2. **"Nothing narrows it".** The permission `drive.file` is only for files that the app made or that you open with it [W23]. The permissions for Docs, Sheets and Slides stand beside it, for all files of their kind. So Drive looks narrower than it is.
3. **In the policy:** five of the six rows say "boundary", and each names a permission.

## The front, read as a stranger

6 things, 2 asked for, 4 not, and 1 with nothing in the way. A stranger believes that a boundary holds sending. In September nothing named there did. Today Google asks, and the front does not say it.

**The sentence that matters** (180 characters): *"It can read all your mail and files, and change files that only you use, and Google does not ask you first. Before it sends, shares or puts something in the trash, Google asks you."* From [W20].

**The switch** (130 characters): *"Connect the addresses that end in /mcp/v1self: they have no tool to send mail or share files. When Google asks, choose Allow once."* From [W5], [W6] and [W20]. The second address still has tools to trash and to change.

**To take it all back:** Google Account, linked apps, this app, Remove access.

[The data for the picture](picture-data.json) passes the check of rm-30.

## Not checked

- **Nothing was tried.** The questions of Google are what its pages say. If Claude shows them well, and what it does in Cowork, was not seen. Claude's page says that they show in chats on claude.ai and in the apps, and not to expect them "in Cowork where it’s separate from chat" [W28].
- What each question says to the person, and if it can be understood.
- The tools of the People server. Its list was not found.
- A company account was read only for its defaults.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **W1** Google, [Configure the Workspace MCP servers](https://developers.google.com/workspace/guides/configure-mcp-servers). The page's own date: 2026-12-18
- **W2** Google, [Configure the Gmail MCP server](https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server). The page's own date: 2026-12-18
- **W5** Google, [Gmail, list of tools](https://developers.google.com/workspace/gmail/api/reference/mcp). The page's own date: 2026-11-26
- **W6** Google, [Drive, list of tools](https://developers.google.com/workspace/drive/api/reference/mcp). The page's own date: 2026-12-04
- **W9** Google, [Chat, list of tools](https://developers.google.com/workspace/chat/api/reference/mcp). The page's own date: 2026-12-17
- **W11** Google, [Control which apps access Workspace data](https://knowledge.workspace.google.com/admin/apps/control-which-apps-access-google-workspace-data). The page's own date: 2026-12-18
- **W15** Google, [Calendar, list of tools](https://developers.google.com/workspace/calendar/api/v3/reference/mcp). The page's own date: 2026-11-24
- **W16** Google, [Docs, list of tools](https://developers.google.com/workspace/docs/api/reference/mcp). The page's own date: 2026-11-24
- **W17** Google, [Sheets, list of tools](https://developers.google.com/workspace/sheets/api/reference/mcp). The page's own date: 2026-11-27
- **W18** Google, [Slides, list of tools](https://developers.google.com/workspace/slides/api/reference/mcp). The page's own date: 2026-11-24
- **W19** Google, [Tasks, list of tools](https://developers.google.com/workspace/tasks/reference/mcp). The page's own date: 2026-12-16
- **W20** Google, [User approvals with form elicitation](https://developers.google.com/workspace/guides/mcp-elicitation). The page's own date: 2026-12-18
- **W23** Google, [Choose Drive API scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth). The page's own date: 2026-09-03
- **W25** Google, [Drive, share_file](https://developers.google.com/workspace/drive/api/reference/mcp/tools_list/share_file). The page's own date: 2026-12-17
- **W26** Google, [Drive, search_files](https://developers.google.com/workspace/drive/api/reference/mcp/tools_list/search_files). The page's own date: 2026-12-17
- **W28** Anthropic, [MCP elicitation in Claude](https://claude.com/docs/connectors/building/elicitation). The page's own date: not given
- **A1** Anthropic, [Use Cowork safely](https://claude.com/docs/cowork/safety.md). The page's own date: not given

Texts: CC BY 4.0.
