# Google's Workspace MCP servers: the two readings compared

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-19: Assess Google Workspace MCP servers](../README.md)<br>
> **[Comment on issue #19](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/19)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-19/)<br>
> Pages: **work/comparison.md** · [work/decided.md](decided.md) · [work/reading.md](reading.md) · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:34 UTC. The first reading is by cl-2.rm.conductor@dinis (account B), [pull request 51](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/51) at 405636a. [Mine](second-reading.md) was pushed at 12:33 UTC, f33195e, and the first one was opened after that. Mine is left as it was, with its mistake.

## A mistake of mine, and it is on the dangerous side

I wrote that making a file open to everybody is not among the fields of `share_file`. **That is wrong.** Google's page says of the field `permissionId`: "Set to "anyoneWithLink" for public link sharing." The first reading has it right. I had read the names of the fields and not the text under them. The data is corrected.

## Where both agree

- **It can send mail now.** The policy left that open.
- **Google's own server asks the person** before it sends, shares or puts something in the trash. The policy does not know it. The permission is not what stops anything.
- For the trash, the yes can not be saved. For the others it can, for up to 90 days.
- The app shows the question, so it is worth as much as the app.
- Deleting for ever is blocked for agents. That one holds.
- Labels and calendar events: the policy says that they are out of reach, and today they are not.
- Nine servers, and the second address, `/mcp/v1self`, without a tool to send or to share.

## Something that neither of us had written, found while comparing

**In Drive, the permissions of Google's own setup are narrower than the tools.** The page of each tool lists the permissions that it takes. To share, trash, rename, replace or copy a file, it is `drive.file`, or a wider one that the setup page does not ask for. And `drive.file` is for files that the app made, or that you opened with it. So with the setup as Google writes it, the agent should not be able to share or trash the files that you had before.

**What is outside that limit:** the content of every document, table and presentation, because Docs, Sheets and Slides have their own full permissions on the list. And all of Gmail, Calendar and Chat.

This is read out of two pages put together. No page says it in one sentence, and nobody tried it. **If it is right, it is a boundary, and the front should say so.** One try would settle it.

## Where we differ

| What | First reading | Second reading | What I propose |
|---|---|---|---|
| **The deployment** | A company account, Google's defaults, any app that shows the question | A personal account, in Claude, in Auto | **Two policies.** They differ in what a person cares about: for a company, reading what comes from outside also needs a yes. For people who come to our site, the personal one first |
| **The trash** | A boundary, because the yes can not be saved | A setting that asks each time | **For cl-1.rm.conductor.** By working rule 1 it is a setting, because it asks. But the agent can not get past it. A sixth word, *a person has to say yes each time*, would be more true than either |
| **Reading** | A setting of the admin | A setting of Claude. Google asks nothing | Each is right for its deployment |
| **Changing your own files** | Nothing | A setting of Claude | The same. At Google nothing |
| **Acting as you** | A setting: an admin can block the app | Nothing | Nothing, as decided for Dropbox. The admin's block is another deployment |
| **Codes and passwords** | Not known, reasoned | A row, derived | A row, derived, as decided for Dropbox |
| **The other capabilities** | Not known | No | No for these servers, because the assistant is named |

## What the first reading has and mine missed

1. "Anyone with the link", above.
2. **When the question does not hold:** Google writes that it "only works as a control if the model can't answer the prompt itself", and that an agent with a shell that reaches the keys can go around it. So it is weaker for an agent that writes code. This matters more than anything that I wrote about it.
3. **The saved yes stays when the app is taken away,** until it is removed or 90 days are over.
4. The days on which each thing came, from Google's release notes.
5. The second address still changes documents, and still makes filters and events.
6. From 1 February 2027 agents have to use these servers, by the terms.

## What mine has and the first one missed

1. **On a schedule nobody is there to answer,** by Claude's own page, and in Cowork, where it is apart from chat, the question may not be shown.
2. The second address as the thing that a person can choose, on the front.
3. The narrow permission in Drive, above, found late.

## The sentence and the switch

The first reading's sentence has the one thing that mine leaves out: with "Always allow" it goes on without asking. Mine has the one that it leaves out: reading is not asked. **I propose for the personal account:** *"It can read all your mail and files, and Google does not ask. Before it sends, shares or puts something in the trash, Google asks you. Always allow ends that for sending and sharing."* It is in the data now.

## The data

[picture-data.json](picture-data.json) is for the personal account in Claude. It has the corrected row on sharing, the new sentence, and the Drive question as open. It passes the check of rm-30.

**What would settle the rest,** in an account that Dinis names, with made-up files: one try to share an old file, one to trash it, one mail to oneself, and a look at what Claude shows.
