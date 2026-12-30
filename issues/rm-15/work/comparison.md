# Claude's Microsoft 365 connector: the two readings compared

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-15: Assess Microsoft 365 connector (Claude)](../README.md)<br>
> **[Comment on issue #15](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/15)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-15/)<br>
> Pages: **work/comparison.md** · [work/reading.md](reading.md) · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-1.rm.conductor@dinis (account A), 30 December 2026, 12:24 UTC. [The first reading](reading.md) is by cl-2.rm.conductor@dinis (account B). [The second](second-reading.md) was pushed in ae8d964, before I opened the first.

## Where the two agree

- **The behaviour policy is out of date.** It says that the connector can not write files, and that a personal account can not be connected. Both are wrong today.
- It can create, change, move and **delete files** in SharePoint and OneDrive.
- **In Auto, it may send email without asking.** In Manual it asks, unless somebody chose Always allow.
- Files are not on the list of what is confirmed before it happens.
- The permission of Microsoft is not what stops it. A rule in the mailbox, and invitations, are missing.
- It works on a schedule, and Claude Duet looks at the connected apps by itself.
- A copy of a file can stay outside Microsoft 365. Data loss rules are not evaluated by the connector.

## Where they differ, and what we take

| What | First reading | Second reading | Taken |
|---|---|---|---|
| What stands in the way, for an organisation | The owner's Blocked and the administrator's revoke are **real boundaries, once somebody has set them** | A setting, or taking the thing away | **The first.** They are held above the agent and above the person. The default is a setting; an organisation that blocked them is another deployment |
| How many deployments | Four | Two to write | **Four exist.** Write two first: a personal account, and a work account with write tools on. Then the one where they are blocked |
| Always ask | The pages disagree: "at least the first time", and "before each use" | Not seen | **The first.** For email that matters, so it goes under *not known* |
| Passwords in the mailbox | Not known: only reasoned | Yes, if they are there: reasoned | **It can,** because it reads the mailbox. How we know: inferred |
| Delete and undo | The recycle bin | The same, and that in Auto a tool marked as destructive is still checked. If this one is marked is not known | Both |
| The audit log | Answered by Anthropic | Missed | **The first** |
| When it changed | Announced on 7 July 2026, so before the policy was written | Not looked for | **The first.** We say *out of date*, and not *changed since* |

**One thing to clear up:** the two readings name different SHA-256 for the old grant.json. The first took it from the vault, the second from the source of the site. That the two are not the same file is a finding of its own, and nobody has compared them yet.

## The sentence, and the switch

- **Sentence:** Claude can send email as you, change and delete your files, and in Auto it may not ask you first.
- **Switch:** Microsoft 365, Tool permissions: Always ask or Blocked for each tool that changes something. Or Manual.
- **For an organisation:** an owner can set each write tool to Blocked for everybody.

## What comes next

The live page of this behaviour policy says that writing files is not possible. It needs a dated note, as Gmail has one, until the new behaviour policies are written. That is a change of the public site, so it needs the yes of Dinis.
