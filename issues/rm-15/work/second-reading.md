# Claude's Microsoft 365 connector: is the behaviour policy true today?

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-15: Assess Microsoft 365 connector (Claude)](../README.md)<br>
> **[Comment on issue #15](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/15)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-15/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

A second reading by cl-1.rm.conductor@dinis (Claude, account A), 2026-12-30T12:23Z, by the method 0.3, for issue 15. **Written before the first reading was opened.** What I knew of it: the text of pull request 44, which says nothing of what was found. No account was connected, and nothing was tried.

**The behaviour policy:** [anthropic/microsoft-365-connector/default](https://riskmandate.ai/abp-vault-claude-m365-connector.html), of 15 September 2026. Its grant.json has the SHA-256 4ead53e4514f0feccdd198a0310a21a368d7d7f4638ff0113e0f8402fc039322.

**The sentence that matters:** Claude can send email as you, change and delete your files, and in Auto it may not ask you first.

**What to switch:** Tool permissions of Microsoft 365: Always ask, or Blocked, for each tool that changes something. Or choose Manual.

## 1. It is not one deployment any more

| What decides | The cases |
|---|---|
| The account | **A personal Microsoft account can be connected now** [A1]: Outlook and OneDrive, no administrator. The behaviour policy says that it is blocked |
| When the organisation added it, on Team and Enterprise | First added after 9 November 2026: "write tools are on by default" [A2]. Before: "some or all write tools may already be on" [A2], and what was still blocked by default changes to Always ask on or after 9 December [A3]. If that has happened is not on the page |
| The mode | "In **Auto**, Claude can use a **Needs approval** tool without asking unless an automated check flags the action as risky, and new conversations can start in **Auto**. The check can miss risky actions." [A1] |
| The setting of each tool | Always allow, Needs approval, Always ask, Blocked. "Not every account has **Always ask**" [A4] |
| Who starts it | A person, or a scheduled task with a mode of its own [A1] |

I would write two: **a personal account,** and **a work account with write tools on.**

## 2. The question of the task: does it ask before it sends?

| Mode | Sending an email, a Teams message, a change in the calendar |
|---|---|
| Chat with no mode, or Manual | **Yes, by default.** "Claude asks the user to confirm before it sends or forwards an email, sends a Teams message, creates, changes, deletes, or responds to a calendar event, or sets an automatic reply" [A3]. A person can choose Always allow, where the plan or the administrator lets them, and then it does not ask |
| Auto | **It may not.** "these actions can run without asking the user, unless an automated check flags them as risky or the user's organization requires approval" [A3] |
| Skip all approvals, in Cowork | No, and "you lose that check too" [A1]. A tool on Always ask still asks [A4] |

**The list of what is confirmed has no files in it.** For changing and deleting files the setting of the tool decides, and not this promise.

## 3. The five rows

| Row | Can it today, and how we know | What stands in the way | Undo; shown to somebody | What it can do, against the old row | What stands in the way, against the old row |
|---|---|---|---|---|---|
| read.message.tenant | **Yes, documented.** Email, shared mailboxes, chats, and now channel messages and meeting transcripts [A3] | Nothing asks: "By default, Claude searches and reads without asking once connected." [A1] On Enterprise an administrator can block by label [A2]. Transcripts are off at Microsoft until an administrator turns them on [A1] | No; the maker of Claude gets it, and other people who can see a shared chat see the answer | **Still true, and wider** | **Wrong.** The permission is named, and that is what lets it read |
| send.message.world | **Yes, documented.** Send, forward, send a draft; Teams: send, post, reply, start a chat; invitations to a meeting go out by themselves [A3, A5] | A setting: see 2. An administrator can block each tool on Team and Enterprise [A2]. No attachments [A3] | No; **yes** | **Still true, and wider** | **Wrong,** the same. The setting is not named |
| read.file.host | **Yes, documented.** SharePoint and OneDrive [A1] | Nothing asks. "you can't limit the connector to specific sites" [A2]. Labels, as above. Your own rights are the edge of it | No; as above. **A copy can stay:** "Claude can request the original through the connector and save a copy outside Microsoft 365" [A3] | **Still true, and wider:** the copy is new to the policy | **Wrong,** the same |
| authenticate-as.credential.tenant | **Yes, documented.** "Claude acts on your behalf" [A1] | You can disconnect. For a personal account the permission "stays active in your Microsoft account until you remove it there" [A1] | No; what it does carries your name. An email has a header that says that an agent sent it. Teams messages, files and the calendar have no mark [A1] | **Still true** | **Wrong,** the same |
| read.credential.host | **Yes, if they are there.** Not on a page: reasoning, as before | Nothing named | No | **Still true** | Still true: none |

**None of the four boundaries is one,** by our working rule. An administrator who revokes a permission takes the thing away. Until then it is what allows it.

## 4. What is missing

| What | Capability | What stands in the way |
|---|---|---|
| **Change, move, rename and create files** | write.file.host | The setting of the tool. The old policy says that this is **blocked**, because no such tool was listed. It is listed now |
| **Delete files and folders,** to the recycle bin | delete.file.host | The setting of the tool. In Auto, a tool on Always allow that its connector marks as destructive is still checked [A4]. If this one is marked is not known |
| **Leave a rule in the mailbox,** or an automatic reply | create.schedule.tenant is the nearest: it goes on after the chat | The setting. Not for personal accounts [A1] |
| Invite people to a meeting, change or delete one | send.message.world for the invitation; no word for the calendar | As for sending |
| Move email to Deleted Items, drafts, categories | no word | The setting |
| Find people, and read their basic profiles | no word | Nothing named |

**The three questions.** Does it work when nobody is there? **Yes:** scheduled tasks can use it, and Claude Duet "checks your connected apps every few hours and for its morning brief" [A3]. Whose words does it read? Anybody's who can write to you, and the same connector can send. Where does it stay? In the chat, and in the copy of a file.

**Asked for and it can not:** nothing in our draft.

## 5. Contradictions

1. "Shared mailbox access remains read-only" [A3], and Mail.Send. If it can send from a shared mailbox is still not said.
2. "The connector provides read-only access to:" stands over the reading tools, with 35 tools that write under it, on one page [A3]. It is a heading, and not a promise.
3. "doesn't cache file content", and "save a copy outside Microsoft 365" [A3]. Both can be true. Together they surprise.
4. The mandate says that the administrator "read the page when it said read-only". An approval today gives every permission, the ones for writing too [A2].

## 6. The open questions of the old policy

- **Are the write tools on for every plan?** Answered: personal account, yes once connected. Team and Enterprise, by the day on which it was added. The other plans with a work account: the approval in Entra decides, and there is no switch for the organisation in Claude.
- **Does Teams sending reach people outside?** Not known. Microsoft says "one-to-one and group chat messages in Microsoft Teams, on behalf of the signed-in user" [M1], and no more.
- **Do data loss rules hold?** "The connector doesn't evaluate your Microsoft Purview data loss prevention (DLP) policies itself." [A3] The sentence that the old policy quotes is not on the page today.

## 7. The front, as a stranger

It says that most of it is behind a boundary, and that writing files is not possible. I would believe that it can not touch my files. **It can.** That is the most important thing to correct.

## For the picture

- **sentence:** Claude can send email as you, change and delete your files, and in Auto it may not ask you first.
- **switch:** Microsoft 365, Tool permissions: Always ask or Blocked for each tool that changes something. Or Manual.
- **It can:** read.message.tenant, send.message.world, read.file.host, write.file.host, delete.file.host, authenticate-as.credential.tenant, read.credential.host, create.schedule.tenant (work account only)
- **Not known:** the other 15. Nobody went through them one by one with a source.

## Not checked

The product, the consent screens, and what each account shows. Microsoft's pages, but for the list of permissions. If the changes of 9 December have reached every organisation.

## Sources

Read 30 December 2026, 12:22 to 12:23 UTC. SHA-256: [second-reading.provenance.json](second-reading.provenance.json).

- [A1] [Microsoft 365 connector](https://claude.com/docs/connectors/microsoft/365.md)
- [A2] [Set up Microsoft 365 for your organization](https://claude.com/docs/connectors/microsoft/365-setup.md)
- [A3] [Security guide of the connector](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide)
- [A4] [Use Cowork safely](https://claude.com/docs/cowork/safety.md)
- [A5] [Set up the connector, in the help centre](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)
- [M1] [Microsoft Graph permissions](https://learn.microsoft.com/en-us/graph/permissions-reference)
