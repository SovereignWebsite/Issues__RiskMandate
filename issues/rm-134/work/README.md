# Google Gemini: what it can do by itself, and its real switches

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-134: Google Gemini: what it can do by itself, and its real switches](../README.md)<br>
> **[Comment on issue #134](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/134)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-134/)<br>
> Pages: **work/README.md** · [work/decided.md](decided.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 31 December 2026, pages read from 08:10 to 08:11 UTC. **For:** the Gemini app on the web, with a personal Google account, a person of 18 or over. From Google's own help pages in English only. No account was connected, and nothing was tried. **Account C has looked up the quotations:** all 28 are on their pages, 31 December 2026, 13:35 to 13:37 UTC ([its note](https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/dev/site/factory/dinis-cruz/account-c/outbox/2026-12-31__to-cl-1-and-b-maestro__second-reading-rm-134-to-136.md)). What it found wrong is corrected here.

**In one line:** Gemini has a real switch for one chat, *Temporary chat*. In it, the connected apps and the memory are off. Google Search is not, by what we read: the page says so for History off and for signed out, and does not name the temporary chat [A2].

## 1. What it can do by itself, or in connected accounts

| Thing | Answer | Google's words |
|---|---|---|
| Search the web | **Yes,** always | "Gemini can always use public information from Google Search, even if History is off or you’re signed out." [A2] |
| Remember, and read other chats | **Yes,** if Memory is on | "Gemini can learn from your chats to understand more about you and your world." [A4] |
| Mail | **Read, draft, reply, forward,** if Google Workspace is connected | In a chat: "Summarize, get quick answers, and find information from Google Workspace services like Gmail, Docs, and Drive" [A3]. In a task: "Compose email drafts, forward emails, or reply to existing email threads." [A7] |
| Files in the cloud | **Read, rename, delete** in a task, if connected. In a chat it can not manage them [A3] | "Search for files, read file contents, rename or delete files, check metadata, and view recent documents." [A7] |
| Run programs | **Yes,** in a task, on a computer of Google | "Gemini can use a remote computer to run code and handle complex tasks." [C1]. It has no internet there unless you turn it on: "By default, the remote computer Gemini uses for your tasks is not connected to the internet." [C1] |
| Make files | **Yes** | "Gemini Apps let you create and edit files directly in your chats." [A1] |
| Use a browser as you | **Yes,** in a task | "Gemini has access to all the same sites that you do, including sites you’re signed into." [A7] |
| Act later | **Yes,** if you ask for a schedule | "Gmail monitors: schedule tasks to run when you receive an email that satisfies a Gmail filter." [A8]. For that one you pay. A chat can hold a schedule too [A6] |

**Does it ask first?** For tasks, by default most things in Google's own apps do not ask: they "are set to “Allow” to reduce interruptions" [C2]. Sending is different: "Even if you update your permission preferences, very sensitive actions require your permission each time." [A7], and the list under it begins with "Sending communications, deleting your data" [A7].

## 2. The real switches

**For one chat only**

| Switch | Way | What it does | What it does not |
|---|---|---|---|
| **Temporary chat** | On the web, next to *New chat*, *Temporary chat* [A1] | No connected apps, no Gems, no personal answers, not in the recent chats [A1] | Search stays. Google keeps it: "Temporary chats and chats you have when your History setting is off are retained with your account for around two months" [B2] |
| **Personal Intelligence off** | In the text box, *Tools*, then turn it off [A5] | "your chat won’t be personalized based on the memory of your Gemini chats, instructions for Gemini, or info from Connected Apps" [A5] | It says "personalized". If Gemini still opens your mail when you ask for it, the page does not say. So it is not in the data file. Not everybody has the switch: "We're gradually releasing this feature, so it might not be available to you just yet." And turned off in the middle of a chat, "Gemini can still use earlier parts of that chat as context." [A5] |

**For every chat**

| Switch | Way | What it does |
|---|---|---|
| One app | *Customize*, *Connectors*, the app, *More options*, *Disconnect* [A2] | Gemini does not use it again. "If you only disconnect the app, Gemini might still use the info if it’s in a past chat." [A5] |
| One action in an app | *Customize*, *Connectors*, the app, *Available actions*, *Always ask* [C2] | "Gemini asks before each action." [C2]. For Google's apps this holds in tasks only [C2] |
| Memory | *Settings*, *Personal Intelligence*, *Memory* [A4] | No memory of past chats |
| Task mode | *Settings*, *Task settings*, under *Use task mode to hand off work*, *Turn off* [A7] | No tasks and no agent. "Your schedules and tasks are paused and not deleted." [A7] |
| History | *Settings*, *Gemini History*, *Turn off* [B3] | Takes most apps, memory, schedules and tasks with it. On the web Workspace is not there any more [A2] |

## 3. What stays, whatever they switch

- **Google Search.** See the first row. I found no switch.
- **About two months at Google,** also for a temporary chat and with History off [B2]. "Temporary chats are not used to train Google’s AI models." [B2]
- **People can read chats.** "Regardless of your settings, Google uses your chats to respond to you and help protect Google, our users, and the public, including with help from human reviewers." [B2]. This is a thing that a page for Gemini should say.
- After you disconnect an app: what stands in old chats [A5].

## 4. Can a person paste a picture into a new chat?

**Add it: yes.** "Optionally, to add a file or image to your prompt, click Add files" [A1]. You have to be signed in [A1].
**Paste it: not said** for the web app. The word is there only for Gemini in Chrome: "You can copy and paste images from a webpage." [B1].
**Add one to a temporary chat: not said.** It is not on the list of what does not work there [A1]. **This matters most,** because the page would tell people to do both. One look in a real app answers it.

## 5. The data

[gemini.json](gemini.json), in the form of `claude.json`. Not filled:

- `picture`: there is none for Gemini yet
- `colour`, `pale` and `other`: a choice of who makes the page
- `best` has the temporary chat and the disconnecting. The second is for every chat, and says so

## Where the pages do not agree

1. **Sending.** The page on tasks says that it always asks [A7]. The page on the agent offers "Always allow" in the same breath as sending an email: "Before Gemini sends an email, updates a calendar event, or interacts with a website on your behalf, it will ask for your permission." [A9]. Which one wins is not said there. I would write *it is designed to ask*, and not *it always asks*.
2. **The names move.** The same setting is "Keep Activity" on one page [A4] and "History" on the others. Older copies of the pages say "Spark" for tasks. The way to a switch has to be looked up again before a page goes live.

## Not the same everywhere

Tasks: "except in the European Economic Area, Nigeria, Switzerland, and the United Kingdom" [A7]. Personal Intelligence is not there either [A5]. The agent is in four countries: "Available in the US, Australia, Canada, and South Korea" [A9]. So a reader in the United Kingdom has a smaller Gemini than this list. A page for all has to say "maybe".

## Not known

- If a temporary chat can start a task or run code. Both need History [B2], and a temporary chat has none of the services that need it [A1], so I think not. No page says it in one sentence
- If Google Workspace is connected before a person says yes
- If task mode is on when a person starts
- The apps for the phone: only the web app was read

## Sources

All read on 31 December 2026. Google's pages show no day of their own. Minutes, SHA-256 of the page and of its text, and each quotation with its page: [provenance.json](provenance.json).

- [A1] Google, [Use Gemini Apps](https://support.google.com/gemini/answer/13275745?hl=en&co=GENIE.Platform%3DDesktop)
- [A2] Google, [Use & manage Connected Apps in Gemini](https://support.google.com/gemini/answer/13695044?hl=en&co=GENIE.Platform%3DDesktop)
- [A3] Google, [Connect the Google Workspace app to Gemini Apps](https://support.google.com/gemini/answer/15229592?hl=en)
- [A4] Google, [Get personalization with memory of your past Gemini chats](https://support.google.com/gemini/answer/16598469?hl=en)
- [A5] Google, [Connect your Google apps to personalize your Gemini experience](https://support.google.com/gemini/answer/16598406?hl=en&co=GENIE.Platform%3DDesktop)
- [A6] Google, [Schedules in Gemini Apps](https://support.google.com/gemini/answer/16316416?hl=en&co=GENIE.Platform%3DDesktop)
- [A7] Google, [Manage your tasks & workflows in Gemini Apps](https://support.google.com/gemini/answer/17094507?hl=en)
- [A8] Google, [Create & manage schedules for tasks in Gemini](https://support.google.com/gemini/answer/17094710?hl=en)
- [A9] Google, [Use & manage your agent in Gemini Apps](https://support.google.com/gemini/answer/19051148?hl=en&co=GENIE.Platform%3DDesktop)
- [B1] Google, [Attach & analyze files in Gemini Apps](https://support.google.com/gemini/answer/14903178?hl=en&co=GENIE.Platform%3DDesktop)
- [B2] Google, [Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en)
- [B3] Google, [Manage & delete your history in Gemini Apps](https://support.google.com/gemini/answer/13278892?hl=en&co=GENIE.Platform%3DDesktop)
- [C1] Google, [Monitor & manage the remote computer for tasks in Gemini](https://support.google.com/gemini/answer/18789153?hl=en&co=GENIE.Platform%3DDesktop)
- [C2] Google, [Manage browser & app permissions for tasks in Gemini](https://support.google.com/gemini/answer/18766567?hl=en)
