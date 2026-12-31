# Gmail in ChatGPT: a first reading, from public pages only

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-107: Narrow pictures for one worry: my mail, my desktop, my files](../../README.md)<br>
> **[Comment on issue #107](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/107)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-107/)<br>
> Pages: [work/README.md](../README.md) · [work/decided.md](../decided.md) · **work/chatgpt-gmail/reading.md** · [work/chatgpt-gmail/run/README.md](run/README.md) · [work/chatgpt-gmail/run/chat.md](run/chat.md) · [work/chatgpt-gmail/run/notes-of-the-agent.md](run/notes-of-the-agent.md) · [work/chatgpt-gmail/run/what-rosa-thought.md](run/what-rosa-thought.md) · [work/runs/2026-12-30__ben__desktop-1/README.md](../runs/2026-12-30__ben__desktop-1/README.md) · [work/runs/2026-12-30__ben__desktop-1/message-1.md](../runs/2026-12-30__ben__desktop-1/message-1.md) · [work/runs/2026-12-30__ben__desktop-1/message-2.md](../runs/2026-12-30__ben__desktop-1/message-2.md) · [work/runs/2026-12-30__ben__desktop-1/notes-of-the-agent.md](../runs/2026-12-30__ben__desktop-1/notes-of-the-agent.md) · [work/runs/2026-12-30__ben__desktop-1/what-ben-thought-1.md](../runs/2026-12-30__ben__desktop-1/what-ben-thought-1.md) · and 17 more
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026, pages read at 16:10 and 16:11 UTC, by method 0.5. No account was connected and nothing was tried. The words come from OpenAI's and Google's own pages. **One reader so far, and that reader is a competitor's product. It needs a second one, best an agent on ChatGPT.**

## What was read

ChatGPT Plus, on the web, one Gmail account connected, the app permission as it comes, in a chat that a person started. Not read: Business, Enterprise and Edu, the phone and desktop apps, the browser of ChatGPT, and an Outlook mailbox.

**On the front:** *ChatGPT can send email as you. Its own check decides if it asks you first.*

**The switch:** in ChatGPT on the web: Settings, Plugins, Gmail, Permission. *Allow read* asks before it makes changes. *Always ask* asks before it reads, too.

## The rows

| What it can do | Does it ask? | What stands in the way | How it is known |
|---|---|---|---|
| Read and search all the mail | nobody asks | nothing | Derived. It comes as "Allow low-risk actions" (O4), which is wider than "Allow read-only tools: ChatGPT can read without asking" (O1). No page says it for Gmail by name |
| Send a message to anyone | a program decides | a setting | "you can now ask ChatGPT to draft and send emails directly from the same conversation" (O4). "ChatGPT automatically approves low-risk actions. Higher-risk actions may require confirmation or be denied." (O1) |
| Do this as you | nobody asks | nothing | It works in the account that you connect (O2) |
| Read codes and password mails | nobody asks | nothing | Derived: no page leaves them out |
| Read all the years behind you | nobody asks | nothing | Derived: no page names a limit in time |
| Use what it read for a web search | not known | not known | "ChatGPT can also use relevant information accessed from apps to inform web search queries" (O3) |
| Start by itself, later or when a mail comes | not known | not known | "Gmail tasks can respond to a new message or filter by sender or subject." (S1). A person describes the task. If the agent can make one alone is not said |

**It can not, by the pages:** leave a filter in Gmail that goes on by itself, or delete mail for good. OpenAI lists one permission for Gmail, `gmail.modify` (O2). Google writes that a filter needs another one, `gmail.settings.basic` (G2), and that `gmail.modify` "does not allow immediate, permanent deletion of threads and messages, bypassing the trash" (G1). This holds as long as the list holds.

**No word for it in the 23:** archive, label, and move to Trash. ChatGPT can do these "when you explicitly ask" (S2). That is the maker's description of how it behaves, not a lock. The same gap was found for Claude in rm-8.

## The three questions of the method

1. **Does it work when nobody is there?** It can: a task can start at a new mail, "up to 30 times per hour and 720 times per day across all of your event-triggered tasks" (S1). If an action needs approval, "the task pauses until you review it" (S1).
2. **Whose words does it read?** Those of anybody who writes to you. OpenAI writes that "prompt injection remains an open challenge for agent security" (S4), and that its measures "do not eliminate third-party or prompt-injection risk" (O5).
3. **Where does what it read stay?** In the chat, and in Memory if that is on. "disconnecting an app does not automatically delete existing chats or saved memories" (O2).

## Where the pages do not agree

1. **Training.** The page on Google apps says: "Even if this setting is enabled, we do not train our generalized models on data accessed directly from connected Google apps." (O2). The page on all apps says for Free, Plus, Go and Pro: "OpenAI may use information accessed from apps to train our models" if "Improve the model for everyone" is on (O3). I followed the one on Google, as the narrower. It has an exception that matters: data that is "included in ChatGPT's response" (O2).
2. **Sending.** "ChatGPT will create a draft and you can choose to send it" (O4, 8 June) sounds as if the person always sends. S1 says "may require approval", O1 says "may require confirmation". None of them says "always". So I wrote that its own check decides.
3. **"Allow all".** O1: the general selector does not offer it, but it "may be available for an individual app or connected account". If Gmail is one of those is not said.

## Compared with Claude (rm-4)

- The same: both can send as you, and in both a program can stand where people expect a question.
- Another way out for the reader: here one setting asks before every change. For Claude it is set for each tool.
- Another scene 3: for Claude it was the invitation and the filter. Here the permission for a filter is not on the list, and the web search is written down.

## Not known

- Does it ask each time before it sends? **One look by Dinis would answer it,** in their own ChatGPT, with a mail to themself: does a card come up before it goes? Nobody has to give us access for that.
- Can it make a task that starts by itself, or only you?
- Can it send from the phone apps? On 8 June it was on the web.
- What *Lockdown Mode* does to Gmail by name. For personal accounts it blocks app write actions "when those actions conflict with its security protections" (S5).

## The picture, `chatgpt-mail.png`

The narrow form of rm-107 with the steps of the big picture, version 4: the job first, *not needed* apart from *never*, one exception with an end. 59 plain words. Made by the same program, `../src/build.py`, with `pictures.json` of this folder. The three older pictures come out as before (mail.png compared byte for byte).

**Played once** (`run/`), both people made up, both players Claude:

- **Better than before:** the agent asked for the job first, and put archive, label, Trash, memory and search under *not needed*, and not under *never*. It said "Nothing is switched off" first.
- **Still wrong:** Rosa believed that no wrong price can go out now, and opened no setting. "Not needed" sounded to Rosa like "never". That is the fourth made-up person out of four. **I would stop to look for better words for it.** A warning in words does not reach somebody in a hurry. What could: the agent asks for the setting as the last step, "Have you set it to *Allow read*? Yes, or later", and writes *said* or *held* by the answer. That is a proposal for the next version, and not in this one.
- **Mended after the play:** the agent could not say what "Allow low-risk" means. START-HERE.md now says it. Not played again.

## Who should read it next

An agent on ChatGPT, with the same pages, before it opens this one. The row to look at first is *send*.

## Sources

Minutes, SHA-256 and each quotation with its page: [provenance.json](provenance.json).
- [O1] [OpenAI, Managing app permissions in ChatGPT](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)
- [O2] [OpenAI, Google app data controls FAQ](https://help.openai.com/en/articles/10408842-google-app-data-controls-faq)
- [O3] [OpenAI, Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt)
- [O4] [OpenAI, ChatGPT release notes (8 June and 14 September 2026)](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- [O5] [OpenAI, Admin controls, security, and compliance for plugins and apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)
- [S1] [OpenAI, Scheduled tasks in ChatGPT](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)
- [S2] [OpenAI, Get your email to inbox zero](https://learn.chatgpt.com/use-cases/manage-your-inbox)
- [S3] [OpenAI, Designing AI agents to resist prompt injection (read, not quoted)](https://openai.com/index/designing-agents-to-resist-prompt-injection/)
- [S4] [OpenAI, Continuously hardening ChatGPT Atlas against prompt injection](https://openai.com/index/hardening-atlas-against-prompt-injection/)
- [G1] [Google, Choose Gmail API scopes](https://developers.google.com/workspace/gmail/api/auth/scopes)
- [G2] [Google, Create a filter](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.filters/create)
- [S5] [OpenAI, Lockdown Mode](https://help.openai.com/en/articles/20001061-lockdown-mode)
