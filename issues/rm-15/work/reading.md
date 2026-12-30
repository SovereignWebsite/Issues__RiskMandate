# Claude's Microsoft 365 connector: is the policy true today?

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-15: Assess Microsoft 365 connector (Claude)](../README.md)<br>
> **[Comment on issue #15](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/15)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-15/)<br>
> Pages: [work/comparison.md](comparison.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

A first reading by cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026, by the method v0.2. For issue 15. No account was connected and nothing was tried. A second reader of another account has to write its own before it opens this one.

**The policy:** [anthropic/microsoft-365-connector/default](https://riskmandate.ai/abp-vault-claude-m365-connector.html), of 15 September 2026. Its grant.json has the SHA-256 `222b0a04c2833a18417d81975626efcef56617085474f03373dfbe21e97e831b`.

**The sentence that matters:** it can also create, replace, move and delete files in SharePoint and OneDrive, and the policy says that it can not.

**What an owner can do:** in Claude, set each write tool to Blocked, "including any added later". That holds for every member of the organisation. A person with a personal account has nobody above them who can do it.

## 1. Does it ask before it sends mail?

The question of the task. The policy does not answer it, and the makers' pages do.

| Setting | What the pages say |
|---|---|
| **Manual** | Yes. "Outside "Automatically approve" and "Skip all approvals" modes, in chat and Cowork, Claude asks the user to confirm before it sends or forwards an email" [S1]. A tool that the person sets to Always allow is not asked again, where that can be chosen |
| **Auto** | **Not always.** "these actions can run without asking the user, unless an automated check flags them as risky or the user's organization requires approval. The check can miss risky actions." [S1] |
| **Skip all approvals,** in Cowork | No, "you lose that check too" [C1] |
| **Always ask,** set by the owner | Yes, "at least the first time it uses the tool", in a conversation [C2] |
| **On a schedule** | With Always allow it can run "without asking anyone". With Always ask it "may wait for your answer or finish without the tool" [S1, C3] |
| **Blocked** | It can not send |

**The same question has 11 tools in it:** mail, invitations, automatic replies and Teams messages. **Files, moving mail to Deleted Items, and inbox rules are not on that list.** The page does not say what happens before those.

## 2. It is four deployments

| | Who can stop the tools that write | They start |
|---|---|---|
| **1. Work account, Team or Enterprise, connector first added after 9 November 2026** | The owner in Claude; the administrator in Entra | **On** [S1] |
| **2. The same, added before that day** | The same | Some blocked "until at least December 9, 2026". Then those that nobody set become Always ask [S1]. If that has happened by today, no page says |
| **3. Work account, on Free, Pro, Max or Ultra** | The administrator in Entra. No owner in Claude | Not known |
| **4. Personal account,** on the same plans | Only the person | **On:** "There's no admin setting, so write tools are available once connected." [S1] |

The policy describes work accounts as one, and says that the fourth can not exist. The mode, and a schedule, belong to each.

## 3. The five rows

| Row | Can it today, and how we know | What stands in the way | Undo; shown to somebody | Against the policy: what it can do | Against the policy: what stands in the way |
|---|---|---|---|---|---|
| `read.message.tenant` | **Yes, documented.** Mail, shared mailboxes, Teams chats and channels, and now meeting transcripts [S1] | The owner can block a tool. The administrator can revoke the permission. On Enterprise, a label can block a mail, but "Teams messages, meeting transcripts" are "Not checked and not blocked" [S1]. **By default it reads without asking** [C1] | No; Anthropic keeps what is in the chat | **Still true, and wider** | **Changed.** The permission is no boundary. The block and the revoke are, **once somebody has set them** |
| `send.message.world` | **Yes, documented.** "Send an email as the user". Also Teams, and invitations: "Microsoft 365 automatically sends attendees an invitation or update notice" [S2] | See 1 | No; yes, to whoever gets it. Mail carries a header that an agent sent it, Teams messages do not | **Still true, and wider** | **Wrong** as a boundary by default. The off switch is not only the administrator's: the owner has one in Claude |
| `read.file.host` | **Yes, documented.** Across the tenant, and "you can't limit the connector to specific sites" [C2] | The same as for mail. The person's own rights. "Users cannot bypass SharePoint sharing settings or folder permissions." [S1] | No; the same. **A copy can be saved outside Microsoft 365** [S1] | **Still true** | **Changed,** the same |
| `authenticate-as.credential.tenant` | **Yes, documented.** "Claude acts with the user's own access" [S1] | The administrator can choose who may connect. Conditional Access works in part: a rule about the place is "Not supported" [S1] | No; its acts carry the person's name | **Still true** | **Changed,** the same. The separation of tenants is real, and it does not stop this |
| `read.credential.host` | **Not known.** Reasoned in the policy, and it says so: a mailbox has passwords in it | Nothing for the thing itself. For files and mail, a label | No; no | **Still only reasoned** | **Still true** |

**What is a boundary here, and what is not.** The permission that Microsoft gives is not what stops it. But this connector has two real ones, held by somebody above the agent and above the person: the owner's Blocked, and the administrator's revoke. The pages describe them well. **They stop nothing until somebody sets them,** and since 9 November the tools that write start on. So the answer for the default is a setting, and for an organisation that has blocked them a boundary. That is two policies.

## 4. What is missing

Anthropic's list has 50 tools today, 15 that read and 35 that write [S1]. The policy lists 17.

| What | Capability | In the policy |
|---|---|---|
| **Create, replace, rename, move and copy files** in SharePoint and OneDrive | `write.file.host` | **"Not reachable". Wrong today** |
| **Delete files and folders,** to the recycle bin | `delete.file.host` | The same |
| **Make an inbox rule, or an automatic reply.** It goes on after the chat has ended | `create.schedule.tenant` is the nearest | Missing. What such a rule can do is not on the page |
| Create, change and answer events | `send.message.world` for the invitation. The event has no word | Missing: only the search is there |
| Send in Teams | `send.message.world` | Noted as outside the vocabulary. It fits: a message is a message |
| Drafts, moving mail to Deleted Items, categories | No word | Noted, right |
| Find people by name | No word | Missing |

**The other capabilities:** nothing on the pages for programs, keys, code, browser or money.

**The three questions**
1. **Does it work when nobody is there?** Yes. In scheduled tasks and Claude Code routines, and "Claude Duet also checks your connected apps every few hours" [S1].
2. **Whose words does it read?** Anybody's who can write to the person: mail comes from outside. The same connector can send. The policy marks this as "mixed", and does not say what follows.
3. **Where does it stay?** Tool results stay in the chat that is stored. A saved copy of a file stays outside Microsoft 365, and "deleting the file there, doesn't change the copy". It can be saved "even when the "File downloads from connectors" setting is off" [S1].

## 5. "Not reachable", one by one

| The policy says it can not reach | Today |
|---|---|
| personal Microsoft accounts | **Wrong.** They can, on four plans |
| writing SharePoint or OneDrive files | **Wrong.** And Anthropic announced it on 7 July 2026 [S3], before the policy was written |
| a single SharePoint site: it is all or nothing | Still true |
| other people's private files or mail | Still true. A shared mailbox counts as the person's |
| the Online Archive | Still true |

## 6. Contradictions

**Between the maker's pages**
1. The marketplace lists seven tools, all of them reading [S4]. The guide lists 50.
2. "The connector provides read-only access to" stands over the tools that read, on the page that has the 35 that write. The policy saw this one too.
3. "Always ask" is said to ask "at least the first time" [C2], and elsewhere "before each use of that tool" [C3]. For mail that is a difference.

**Inside the policy**
4. The description says that nobody asked for Teams messages, and no row or tool has them.
5. "Delegated permissions inherently respect Microsoft 365 data loss prevention" is quoted. Today's page says: "The connector doesn't evaluate your Microsoft Purview data loss prevention (DLP) policies itself." [S1]

## 7. The policy's four open questions

| Question | Answer today |
|---|---|
| Are the tools that write on by default? | **Answered:** see 2 |
| Does a Teams message reach people outside? | **Open.** The page names existing chats, channels and new chats. It does not say who can be in them |
| Is data loss prevention enforced? | **Half.** Not by the connector itself. What Microsoft does on its side was not looked at |
| Do the reads appear in the audit log? | **Answered by Anthropic:** "All Graph API calls made by the connector are logged in your organization's Microsoft 365 audit log", with "timestamp, user, operation performed, and resource accessed" [S1]. Not checked at Microsoft |

## 8. The front, read as a stranger

"Five it can do. Two you asked for. One nothing bounds." And: "Two of the three excess rows here sit behind a boundary". I would believe that sending mail is stopped. By default it is not.

**I would write:** "It can read your mail, chats and files, send mail as you, and change or delete files. In Auto it may not ask. In an organisation, an owner can block each tool for everybody. In a new one, all are on until somebody does."

## 9. "Since September": what can be said

- Mail, calendar and files that write: announced 7 July 2026, for Team and Enterprise [S3]. So the policy was not up to date on its first day.
- Teams: "launched in September 2026" [S1]. No day is given.
- 9 November and 9 December 2026: the days of the change to what starts on. They are on the page.
- Personal accounts, transcripts, saved copies, labels: true today. Since when is not known.

## 10. Not checked

- What Microsoft's own pages say: every source here is Anthropic's.
- Which of the four an organisation of ours has.
- The Outlook add-in, and the connector for Claude Desktop with another provider. They are other products.
- If the screens are as the pages say.

## Sources

Read 30 December 2026, 12:18 UTC, if nothing else is said. SHA-256 of each: [provenance.json](provenance.json). Anthropic's help pages say only "Updated over a week ago".

- [S1] [Microsoft 365 connector security guide](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide)
- [S2] [Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)
- [S3] [The connector can now write, not just search](https://claude.com/changelog/microsoft-365-connector-write-tools), 7 July 2026
- [S4] [Microsoft 365 in Claude's marketplace](https://claude.com/marketplace/plugins/microsoft-365)
- [C1] [Microsoft 365 connector](https://claude.com/docs/connectors/microsoft/365.md)
- [C2] [Set up Microsoft 365 for your organization](https://claude.com/docs/connectors/microsoft/365-setup.md)
- [C3] [Use Cowork safely](https://claude.com/docs/cowork/safety.md), 12:11 UTC
- The policy: the vault at its own data, 00:10 UTC, and its page, 12:18 UTC
