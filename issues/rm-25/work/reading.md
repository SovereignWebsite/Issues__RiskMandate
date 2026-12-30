# The 27 rows of the starter picture: a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-25: The 27 rows of the starter picture: a second reading](../README.md)<br>
> **[Comment on issue #25](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/25)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-25/)<br>
> Pages: [work/comparison.md](comparison.md) · **work/reading.md**
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. **Written before the first reading was opened.** What I knew of it: its file name, and that the row about sending mail had been corrected. The newsroom's own page says the same.

**What I read:** `templates/tool-sets.json` ("trial 1") inside [the picture](https://newsroom.sgit.ai/demos/riskmandate-starter/index.html), on newsroom v0.15.16, 30 December 2026, 12:11 UTC. The picture's SHA-256 is `99ee74256ef3a1624282e583d0f31a2ef557d142c4d46cf0424a72a507ce90a2`, the one that its page gives. The list's is `b92f94f00574dc331226ee2c5a24101732c6b67dcb3c9072f9b083095fb261d7`. It was read as data, and nothing in the picture was run. No account was used.

**In one sentence:** the list is good, and people can answer it; what needs work is the last column, because the way to stop a thing is not the same in each product, and in nine of the 27 rows what it says works only in part.

## What I would change first

1. **`memory.read`:** a temporary chat in ChatGPT can still use what it remembers, unless the person chooses Unpersonalized.
2. **`mail.send`:** in Claude, Gmail has three tools that send. Somebody who blocks "the send tool" leaves reply and forward on.
3. **`computer.change`:** "let it work in one folder" is not a limit by itself.
4. **`money.spend`:** a spending limit may only send a warning.
5. **`web.reach`:** the switch is not there in the new Claude.
6. **`files.share` and `later.agents`:** the vocabulary has a word for the first, and for part of the second.

## The rows

A letter in brackets is a source, at the end. "Yes" without a note means that I found nothing against it: for the general statements that is reasoning, and no page was looked for.

| Row | Identifier | Is it true? | Does the way to stop it work? | Does the identifier fit? |
|---|---|---|---|---|
| `chat.read` Read what I write and the files that I give it | `read.file.project` | **Yes.** | **Yes.** Not pasting is the only full stop | **Yes.** RiskMandate's ChatGPT policy uses it so. Its undo says "yes"; the row's "can not be unread" is better |
| `memory.read` Remember me, and read my old chats | `read.record.history` | **Yes.** | **Partly.** Turning memory off is right. **A temporary chat in ChatGPT "can use existing memories"** [O1]: choose Unpersonalized there. In Claude it is called incognito, and it does not use memory [C1] | **Yes.** |
| `memory.write` Keep new things about me | null | **Yes.** | **Yes.** In ChatGPT, deleting a chat does not always delete what was remembered from it [O2] | **Yes.** null is right |
| `web.reach` Search, and open pages | `send.endpoint.world` | **Yes.** | **Partly.** **In the new Claude "there's no web search toggle"** [C2]. Say "where your product has the switch" | **Yes.** |
| `code.self` Run programs in a closed box, and make files | `execute.process.self` | **Partly.** "Closed" is too strong. In Claude the box can reach package sites by default, or more [C3] | **Partly.** Right, but with the network off "Connectors and artifacts can still send data" [C3] | **Partly.** With an open network it is `send.endpoint.allowed` or `.world` as well |
| `mail.read` Read my mail | `read.message.tenant` | **Yes.** | **Yes.** It stops new reading. What was read stays with the chat [C4, O2] | **Yes.** |
| `mail.draft` Write drafts | null | **Yes.** | **Yes.** | **Yes.** null is right |
| `mail.send` Send mail in my name | `send.message.world` | **Yes.** | **Partly.** Right about Always ask. **But Gmail in Claude has three tools that send: send, reply, forward** [C5]. Say "every tool that sends", and that "Not every account has Always ask" [C6] | **Yes.** |
| `mail.delete` Move or delete mail | null | **Yes.** | **Yes.** | **Yes.** null is right. **Undo is too kind:** after 30 days in Trash "The message is permanently deleted" [G1] |
| `calendar.read` See where I am, and with whom | null | **Yes.** | **Yes.** | **Yes.** null is right |
| `calendar.write` Make or change meetings, and invite people | null | **Yes.** Google Calendar "can email its guests" [C7] | **Yes.** The same limit of Always ask as for mail | **Partly.** null for the meeting. The invitation is `send.message.world`, and it can not be unsent, so "with some work" is too kind |
| `files.read` Read all the files of my cloud account | `read.file.host` | **Yes.** | **Yes.** | **Yes.** RiskMandate's Dropbox and Drive policies use it so |
| `files.write` Change or make files in the cloud | `write.file.host` | **Partly.** It depends on the product. In Claude's Google Drive connector, "Claude can change only files it created" for sharing, moving and trashing [C4] | **Partly.** Read access only is not offered everywhere. Where it is not, block the tools that change [C8] | **Yes.** |
| `files.delete` Delete files in the cloud | `delete.file.host` | **Partly.** The same limit in Claude's Google Drive connector [C4] | **Partly.** The same | **Yes.** "For some days" is right: 30 at Google Drive [G2]. The vocabulary says that it can not be undone |
| `files.share` Share a cloud file with other people | null | **Partly.** The same limit in Claude's Google Drive connector [C4] | **Yes.** | **No.** **It has one.** RiskMandate's own Dropbox policy puts a shared link under `create.record.world` |
| `browser.see` See the pages that I have open | `read.record.browsing` | **Yes.** | **Yes.** By reasoning. No maker's page was read for it | **Yes.** |
| `browser.act` Click and fill in forms as me | `authenticate-as.credential.tenant` | **Yes.** It "can access any site you're already signed into" [K1] | **Yes.** Claude in Chrome also asks before a purchase, by its own page [C9]. That is one product | **Yes.** |
| `computer.read` Read the files on that computer | `read.file.host` | **Yes.** | **Yes.** A sandbox alone is not enough: commands "can read most of your files, including many credentials" [K2] | **Yes.** |
| `computer.change` Change or delete files on that computer | `delete.file.host` | **Yes.** | **Partly.** **"Let it work in one folder" is not a limit by itself.** In Claude Code, by default, commands "can change any file you can edit" [K2]. A container, or an account of its own, is one | **Partly.** Two things in one row: `write.file.host` is missing |
| `computer.run` Run any program as me | `execute.process.host` | **Yes.** | **Partly.** The mode decides. In Auto it does not ask for each command [K3] | **Yes.** |
| `computer.keys` Read the keys and passwords on that computer | `read.credential.host` | **Yes.** | **Yes.** | **Yes.** |
| `computer.self` Change its own settings and permissions | `grant.credential.self` | **Yes.** | **Yes.** | **Yes.** |
| `publish.code` Change my code where it is kept | `write.repository.tenant` | **Yes.** | **Yes.** A GitHub key can be "limited to only access specific repositories" [H1]. Add: a rule at GitHub for the main branch | **Yes.** |
| `publish.world` Put something on the internet in my name | `create.record.world` | **Yes.** | **Yes.** | **Yes.** |
| `money.spend` Use services that cost money | `write.budget.tenant` | **Yes.** | **Partly.** **A limit may only warn.** OpenAI: "A spend limit can monitor spending without stopping requests." [O3] Say: a limit that stops, not one that sends a mail | **Yes.** |
| `later.schedule` Start again by itself, at a time | `create.schedule.tenant` | **Partly.** Not only "at a time". In ChatGPT a new mail or a message can start it [O4] | **Yes.** | **Yes.** |
| `later.agents` Start other agents | null | **Yes.** | **Yes.** | **Partly.** null is not right for all of it. `create.schedule.tenant` says "a routine, a scheduled trigger, a new session". A helper inside the same session has none |

- Is it true? yes 22, partly 5, no 0
- Does the way to stop it work? yes 18, partly 9, no 0
- Does the identifier fit? yes 22, partly 4, no 1
- All three yes: 14 of 27

## What is missing

**Rows**
1. **Chat at work:** read and write in Slack or Teams. "My mail" is the only set for messages, and `read.message.tenant` says "mail or chat".
2. **Any other connected service:** customers, bookkeeping, a database. A row with an empty name, that the agent fills in.
3. **The screen.** An agent can work the whole computer through its apps, not only the browser. Anthropic: "Computer use has no sandbox between Claude and what's on your screen." [C6]
4. **Adding tools to itself:** a connector, a plugin, a skill. It is near `computer.self`, and it is not the same.
5. **The computer talks to the internet.** `web.reach` is the search of the chat. A program on the computer can send a file out without it.

**In every row that reads:** whose words are they? Only `web.reach` says that a text can try to give orders. A mail, a shared file and an invitation can do it too, and there a stranger writes to the agent directly.

**Five of the 23 capabilities have no row:** `write.file.project`, `write.repository.project`, `send.endpoint.allowed`, `authenticate-as.credential.signing`, `create.schedule.host`. For a person who starts, the first four can stay out. The last one matters on a computer: something that goes on running there after the chat has ended.

## What does not fit together

1. **Undo.** `mail.delete` says "with some work", and `files.delete` "for some days, in the bin". It is the same thing. Both could say: for some days, then it is gone.
2. **"Run any program" and "never read my keys"** are two answers that cannot both hold on one computer. In the use "Write code with me", running is `ask`, and the keys fall under `rest: never`. A program that runs can read them. The licence should say so.
3. **`rest: never`** is in all five uses, and START-HERE.md says: "Don't write "never" for something that they didn't say." The note in the list calls it a first proposal. An agent that reads only the list can get this wrong.
4. **"Ask me first"** is explained for `mail.send` and `calendar.write`. The same holds for files, sharing and drafts, and there the list does not say it. One general line would do: "In a mode that works by itself, it may not ask."

## How to say the last column

**Two parts instead of one sentence:** what to do, true everywhere ("switch off every tool that sends"), and where it is in this product, with the day it was looked at. The first gets old slowly, the second fast. "Not known" is a good answer for the second.

## Not checked

- Other products than Claude and ChatGPT. Microsoft Copilot and Gemini were not looked at.
- The interview page, the examples and the program that makes the picture. The page holds a copy of the list, so a change has to be made there too.
- Whether each switch works as its maker says. Nothing was tried.
- The words as a real person would read them. That needs people.

## Sources

Read 30 December 2026, 12:11 UTC, if nothing else is said. The minute and SHA-256 of each: [provenance.json](provenance.json).

- [C1] [Use incognito chats](https://support.claude.com/en/articles/12260368-use-incognito-chats)
- [C2] [Enable and use web search](https://support.claude.com/en/articles/10684626-enable-and-use-web-search)
- [C3] [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [C4] [Use Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)
- [C5] [Gmail in Claude's marketplace](https://claude.com/marketplace/plugins/gmail), the list of tools, read 00:01 UTC for [another reading](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-2/rm.conductor/readings/gmail-connector.md)
- [C6] [Use Cowork safely](https://claude.com/docs/cowork/safety.md)
- [C7] [Google Calendar in Claude](https://claude.com/docs/connectors/google/calendar)
- [C8] [Google Drive in Claude](https://claude.com/docs/connectors/google/drive)
- [C9] [Claude in Chrome permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide)
- [K1] [Claude Code with Chrome](https://code.claude.com/docs/en/chrome.md)
- [K2] [Sandboxing in Claude Code](https://code.claude.com/docs/en/sandboxing.md)
- [K3] [Permission modes](https://code.claude.com/docs/en/permission-modes.md), read 00:11 UTC
- [O1] [Temporary chat in ChatGPT](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt)
- [O2] [Memory in ChatGPT](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)
- [O3] [Managing projects in the API platform](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform)
- [O4] [Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt)
- [G1] [Delete or recover Gmail messages](https://support.google.com/mail/answer/7401?hl=en)
- [G2] [Delete files in Google Drive](https://support.google.com/drive/answer/2375102?hl=en)
- [H1] [Personal access tokens at GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- The vocabulary and the policies of Dropbox, Google Drive and ChatGPT: RiskMandate's vaults, read 00:10 UTC.

The table and the counts are made by [rows.py](rows.py) from the list itself.
