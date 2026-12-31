# Microsoft Copilot: what it can do by itself, and its real switches

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-135: Microsoft Copilot: what it can do by itself, and its real switches](../README.md)<br>
> **[Comment on issue #135](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/135)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-135/)<br>
> Pages: **work/README.md** · [work/decided.md](decided.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 31 December 2026, pages read at 08:12 to 08:13 UTC. **For:** the free Copilot of a person, signed in with their own Microsoft account, as it is since 18 August 2026. From Microsoft's own support pages in English only. No account was connected, and nothing was tried. **Account C has looked up the quotations:** all 31 are on their pages, 31 December 2026, 13:35 to 13:37 UTC ([its note](https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/dev/site/factory/dinis-cruz/account-c/outbox/2026-12-31__to-cl-1-and-b-maestro__second-reading-rm-134-to-136.md)). What it found wrong is corrected here.

**In one line:** Copilot has a real switch for web search. The free one, by what we read, reaches far less than ChatGPT or Gemini: mail, files and tasks are named for the paid plans.

## Read this first: there is a new Copilot

Microsoft changed the app: "An updated version of the Microsoft Copilot app for web, desktop, and mobile devices is available as of August 18, 2026." [M3]. Many pages, and most that a search finds, are about the old one. *Copilot Web Actions* is retired: its address leads to "this article has been retired". **So each row below says if its page is about the new app.**

## 1. What it can do by itself, or in connected accounts

| Thing | The free one | Microsoft's words |
|---|---|---|
| Search the web | **Yes,** with a switch | "When web search is on, Copilot Chat and Agents generate a short Bing query based on your prompt." [N3] (new) |
| Remember, and read other chats | **Yes,** with switches | "Copilot Memory automatically collects key details from your previous chat conversations and remembers it for future conversations." [N4] (new; the page names "free Copilot Chat" [N4]) |
| Mail and calendar | **Not known.** The page names only the paid plans | "This article applies to: Personal Microsoft accounts - Microsoft 365 Personal, Family, Premium, Pro." [M1]. There it finds and reads: "Show me emails from Sarah about the budget" [M1]. Sending is not named there |
| Files in the cloud | **Not known,** as for mail | OneDrive and Google Drive, on the same page [M1] |
| Send mail, manage files, use a browser | **No.** It is for Premium and Pro | "Cowork is a Premium or Pro feature in Preview." [N1]. There it can "Draft, reply to, and send email, and manage your calendar." [M6] For some people *Copilot Tasks* may still be there: they "will begin to be migrated to Copilot Cowork over the next few weeks" [N1] |
| Act later | **No** for the free one, by the same line | "Run prompts on a schedule so recurring tasks happen automatically." [M6] is part of Cowork |
| Make files and pictures | **Yes,** maybe with limits | "Create images and Word, Excel, and PowerPoint files that are ready to send and share." [N5] (new). "Feature availability varies by subscription type." [N5] |
| Run programs | **Not known** | No page that I read says it for a person's free account |

**Does it ask first?** In Cowork: "You review and approve sensitive actions before it happens." [M6]. The older page on tasks lists "Actions involving other people, such as sending emails or messages" [M5] among them. It also has an exception that a page should know: "For scheduled or recurring tasks, Copilot may ask for required approvals during setup so the task can run unattended in the future." [M5].

## 2. The real switches

**For one chat only**

| Switch | Way | What it does | What is open |
|---|---|---|---|
| **Temporary chat** | At the top right of the chat page [N6] | "These conversations won’t access or store any personalized information." [N6]. Not in the history [N6] | The page speaks of organizations and administrators. **If a free account has the button is not said.** What it does to web search is not said |
| **Connectors in this conversation** (paid plans) | On Copilot.com, the *+*, then *Use connectors* [M1] | "Then, toggle the connectors you want to use in this conversation on or off." [M1] | The page names Copilot.com, and the menu may have moved with the new app |

**For every chat**

| Switch | Way | What it does |
|---|---|---|
| **Web search** | *Settings*, *Personalization*, *Web search* [M3]. Another page puts it under *Advanced*, at the bottom [N3] | "Use the Web search toggle to turn web search on or off." [N3] |
| Saved memories | *Settings*, *Personalization*, *Saved memories* [M3] | "Turning off Copilot Memory doesn't automatically delete already saved memories." [M3] |
| Chat history as memory | *Chat settings*, *Personalization*, *Chat history* [N4] | "After 30 days, inferences that Copilot made from previous chats are deleted." [N4] |
| What Bing, Edge and MSN know | *Settings*, *Personalization*, *One shared experience* [M3] | They no longer feed Copilot, and Copilot no longer feeds them [M3] |
| Ads made for you | *Settings*, *Personalization*, *Allow ads personalization* [M3] | Other ads stay: "If you use Microsoft Copilot and don't have a Microsoft 365 subscription, you might see advertising in Copilot." [M3] |

## 3. What stays, whatever they switch

- **Do people read chats? For the new app: not known.** The page that says so is only about the old app: "The information in this article applies only to the older version of the Microsoft Copilot app." [M9]. The pages about the new app have no word on it [M3], [Q1], [Q2]. The first version of this page took the old sentence for one that still holds. That was wrong.
- **Ads,** in the free one. Without the switch above they are made for you; with it, they still follow what you write: "Generic ads are selected based on the most recent content of your current conversation" [M3]. For somebody who only wants to talk, this may be the most surprising line of all.
- What was already remembered, until it is deleted [M3].
- **How long chats are kept** in the new app: not found. The old page said 18 months [M2].

## 4. Can a person paste a picture into a new chat?

**Add it: yes.** "File upload in Copilot allows users to upload images or certain supported file types directly into their chat sessions." [Q2]. There is a menu for it: "You can upload multiple images and files to Copilot Chat from your device." [P3].
**Paste it: not said.** No page that I read has the word.

## 5. The data

[copilot.json](copilot.json), in the form of `claude.json`. Not filled, or filled with care:

- `picture`: there is none for Copilot yet. `colour`, `pale` and `other`: a choice of who makes the page
- `card2` and `could` say "paid plans". Somebody with the free one should not read that it opens their mail
- `best` begins with web search, and not with the temporary chat, because only the first is said for a person's own account
- `stays` is about the ads now, from a page on the new app [M3]. Before, it rested on a page that is only about the old one

## Where the pages do not agree

1. **Training.** The older page: Microsoft uses "your voice and conversation activity with Copilot, including the images or files you upload" [M9]. The new one: "Prompts, responses, and your file contents when using the Microsoft Copilot app aren't used to train foundation models." [Q1]. The new one counts since August. An article that quotes the older one is out of date.
2. **Web search** is in two places in the settings, by two pages [M3], [N3].
3. **Connectors.** The page on them names four paid plans [M1]. The Transparency Note says "Copilot can also reference files in your connected online storage providers like OneDrive and Google Drive, with your permission." [Q2], and adds for the whole list "Some advanced features may be available only to users with eligible subscriptions." [Q2].

## Not known

- Does a free account have connectors, and the temporary chat? **One look by a person with a free Copilot answers both**
- Does Copilot open mail or files again in a temporary chat, when it is asked?
- Is a page for Copilot worth it now? The free one can do least of the four. That is for Dinis

## Sources

All read on 31 December 2026. Minutes, SHA-256 of the page and of its text, and each quotation with its page: [provenance.json](provenance.json).

- [M1] Microsoft, [Connecting Microsoft Copilot to other services](https://support.microsoft.com/en-us/microsoft-copilot/connecting-microsoft-copilot-to-other-services)
- [M2] Microsoft, [Microsoft Copilot privacy controls](https://support.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-privacy-controls)
- [M3] Microsoft, [Microsoft Copilot for individuals: your privacy controls and choices](https://support.microsoft.com/en-us/privacy/microsoft-copilot/privacy-controls)
- [M5] Microsoft, [Using Copilot Tasks](https://support.microsoft.com/en-us/microsoft-365-copilot/using-copilot-tasks)
- [M6] Microsoft, [Get started with Microsoft Copilot Cowork for personal accounts (preview)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-cowork)
- [M9] Microsoft, [Privacy FAQ for Microsoft Copilot](https://support.microsoft.com/en-us/microsoft-copilot/privacy-faq-for-microsoft-copilot)
- [N1] Microsoft, [Copilot App Updates for Personal, Work, and School Accounts](https://support.microsoft.com/en-us/microsoft-365-copilot/learning/changes-microsoft-copilot-app)
- [N3] Microsoft, [How web search works in Microsoft Copilot Chat and agents](https://support.microsoft.com/en-us/microsoft-365-copilot/how-web-search-works-in-microsoft-365-copilot-chat-and-agents)
- [N4] Microsoft, [How Microsoft Copilot Chat history works](https://support.microsoft.com/en-us/microsoft-365-copilot/how-microsoft-365-copilot-chat-history-works)
- [N5] Microsoft, [Get started with the Microsoft Copilot app](https://support.microsoft.com/en-us/microsoft-365-copilot/what-is-microsoft-copilot-app)
- [N6] Microsoft, [Personalize what Microsoft Copilot remembers](https://support.microsoft.com/en-us/microsoft-365-copilot/personalize-what-microsoft-365-copilot-remembers)
- [P3] Microsoft, [Add content to Microsoft Copilot Chat prompts](https://support.microsoft.com/en-us/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts)
- [Q1] Microsoft, [Microsoft Copilot for individuals: your activity history](https://support.microsoft.com/en-us/privacy/microsoft-copilot/activity-history)
- [Q2] Microsoft, [Transparency Note for Microsoft Copilot (for individuals)](https://support.microsoft.com/en-us/privacy/microsoft-copilot/transparency-note)
