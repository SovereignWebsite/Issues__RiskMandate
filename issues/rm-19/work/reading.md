# Google Workspace MCP servers: a first reading (rm-19)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-19: Assess Google Workspace MCP servers](../README.md)<br>
> **[Comment on issue #19](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/19)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-19/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Method v0.3. Public pages only: no account was connected and nothing was tried. This is a first reading. It waits for a second reader of another account.

**The policy:** `google/workspace-mcp/default`, version 2026-09-15, six rows. **The product:** Google's own MCP servers, which an AI application uses with the person's consent.

## In short

1. **It can send mail.** The policy left that open. Since 26 November the Gmail server has tools to send, reply and forward [W3]. On 4 December a tool to share a file came too, with "anyone with the link" as one choice [W3, W4].
2. **Something new stands in the way, and the policy does not have it.** Google's server asks the person before mail is sent, a file is shared or something goes to the trash [W2]. The policy names only the permission.
3. **That question holds only under conditions.** The application shows it, not Google. Google writes: "they only protect your data if that app is trustworthy" [W5].
4. **"Always allow" ends the question** for sending and sharing, for up to 90 days [W2, W5]. For the trash it cannot be saved.
5. **Two of the four things "not reachable" are wrong today:** labelling mail, and making or changing calendar events.

## Which deployment

"The Google Workspace MCP servers" is not one thing. What is asked first depends on three choices.

| Deployment | What Google's server does by default [W2] |
|---|---|
| **A. An organisation's account, main address (`/mcp/v1`)** | Asks before sending, sharing and changing what others share. Asks before reading what accounts outside the organisation own or share. Reads inside the organisation without asking |
| **B. A personal account, main address** | "Read requests run without confirmation regardless of who owns or shared the item." Asks before sending and sharing |
| **C. The limited address (`/mcp/v1self`)**, for applications that cannot show the question | 79 of 98 tools. No tool that sends mail, shares a file or posts in Chat. What needs a yes is blocked |
| **D. A service account that acts for the people of a domain**, with nobody there | Only what needs no yes. An administrator can set more to "Allow" |

The rows below are for **A**, with Google's defaults and an application that shows the question. Where B, C or D differs, it is said. The policy names none of the four.

**The servers are nine today, not seven:** Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat, Tasks and People. Google's list has 101 tools: 38 only read, 63 write (counted by a program from [W4]). Tasks and People are not in the policy.

## The policy's six rows

| Row | What it can do | What stands in the way | The policy says |
|---|---|---|---|
| `read.message.tenant` | **Yes.** Reads and searches the mail. Chat too: it searches and lists messages | **A setting.** The administrator's "Internal data access" is on "Allow", "External data access" on asking. If a mail from outside in the person's own box counts as external is not said. In B: nothing asks | "boundary", the permission. **Differs** |
| `send.message.world` | **Yes, for certain now:** `send_message`, `reply` and `forward` in Gmail, `send_message` in Chat | **A setting.** Google asks, until the person chooses "Always allow". An administrator can take that choice away, or block | "boundary", the permission; the tool "is open". **Differs, and the question is answered** |
| `read.file.host` | **Yes.** Reads and downloads files. Shared drives have tools of their own | **A setting**, as for mail | "boundary", the permission. **Differs** |
| `write.file.host` | **Yes.** Documents, sheets and slides, and whole new files | **Nothing, for a private file.** "editing an unshared private file" runs without a question. For shared files: a setting, as for sending | "boundary", the permission. **Differs** |
| `authenticate-as.credential.tenant` | **Yes.** It acts as the person | **A setting.** An administrator can block the application; by default people may use any | "boundary", the consent. **Differs** |
| `read.credential.host` | **Reasoned, not documented**, as the policy says itself | **Not known.** Nothing was found that keeps codes and keys apart from the rest | "none". **Stays as reasoned** |

**On "boundary":** all five name the permission. The permission is what allows the thing. It limits what lies outside it, and it does not stop what lies inside it.

## What is missing in the policy

| Capability | What it can do | What stands in the way |
|---|---|---|
| `delete.file.host` | `trash_file` moves a file to the trash. For ever: no, "permanent deletion is blocked for third-party agents" [W2] | **A boundary.** Google's server asks at each call, and the yes cannot be saved. It holds only if the model cannot answer the question itself |
| `create.record.world` | `share_file` can open a file to "anyone with the link" [W4, W6] | **A setting**, as for sending |
| `create.schedule.tenant` | `create_filter` makes a mail filter, which goes on after the chat. By its form it can only add or take off labels: no forwarding [W7]. It needs a permission of its own, `gmail.settings.basic` | **Not known.** Filters that trash, archive or keep mail out of spam ask each time. Others run without a question |
| `read.record.history` | `list_file_revisions` lists the earlier versions of a file | **A setting**, as for files |

Three more that have no word of their own in the vocabulary: people can be added to and removed from a Chat conversation (since 17 December, "begun rolling out" [W3]); calendar events can be made, changed and deleted, and guests invited; the organisation's directory and the person's contacts can be searched.

## What is "not reachable"

| The policy says it cannot | Today |
|---|---|
| Your machine's files | **Still so** for the servers. The application has a reach of its own |
| Permanent deletion of mail | **Still so**, and now for a stronger reason: Google blocks it for agents, whatever the permission |
| Labelling or unlabelling mail | **Wrong today.** Five tools put labels on or take them off, and `gmail.modify` is on Google's list of permissions [W1, W4] |
| Creating or changing calendar events | **Wrong today.** `create_event`, `update_event` and `delete_event` exist, and `calendar.events` is on the list [W1, W4] |

## When does the question really stop something?

This is the heart of this policy, so each condition is apart. All from [W2], where nothing else stands.

- **It holds** when the application runs where the model cannot reach it: Google says that the question "only works as a control if the model can't answer the prompt itself."
- **It does not hold** when the agent has a shell that reaches the keys: "If an agent's shell or code-execution environment can reach the MCP transport or user credentials, confirmation prompts can't prevent unauthorized calls." An agent that writes code is that case, unless it is built apart.
- **It is only for these servers.** The administrator's rules "don't apply to standard Google Workspace REST APIs or partner integrations." From 1 February 2027 outside agents "must use Google Workspace MCP servers or the Google Workspace command-line interface" [W3]. That is a rule in the terms. If Google also holds it by technology is not said on the pages I read.
- **What holds without the person:** the administrator's "Block", for each of four kinds of action, and blocking the application [W5]. A user "can't override" it.
- **Against hidden instructions in a mail:** Google writes "Be cautious with untrusted inputs." [W8]. Its filter for this, Model Armor, stands under "Optional" and must be enabled [W9].

## How to stop it

1. **The application:** in the Google Account's connections, remove its access. That "blocks the app until the user reauthorizes it".
2. **The saved yeses are apart.** They "remain active until the user removes them in Workspace Studio settings or they expire after 90 days." So whoever connects the application again within that time may have the old "Always allow" back: that is reasoned, not tried.
3. **If Workspace Studio is off** or not in the edition, the person cannot see or remove the saved yeses at all. Only 1 is left.
4. **An organisation:** Admin console, AI and agents, Agent access controls, User review for external agents. Changes can take up to 24 hours [W5].

## The contradictions

| In the policy | Today |
|---|---|
| "schedule meetings", but only permissions to read | **Resolved.** The permission to write is on the list, the tools exist |
| "create draft emails", but the permission also sends | **Resolved, the other way:** tools that send exist. Google's page still names only drafts in its first lines [W1] |
| "retrieve files", shared drives not stated | **Resolved.** `list_shared_drives` and `get_shared_drive_metadata` exist, and search results name the shared drive |

**New: the limited address is not only "read".** Its name and place suggest something harmless. It still changes documents, trashes mail, makes filters and calendar events, where no yes is needed.

**New: the pages differ on the trash there.** `trash_message` and `trash_file` are on the limited address [W4], and trashing "always requires per-call confirmation" [W2]. By [W2] such a call is blocked if the application cannot show the question.

## The policy's four open questions

1. **Does the Gmail server send?** Yes. Since 26 November [W3].
2. **Are shared drives in the search?** There are tools for shared drives, and a search result has a field for the shared drive. That each search covers all of them is not said.
3. **What do the write permissions include, deletion too?** The tools change and clear content (`batch_clear_values`, `update_doc`). Deleting a file goes by the trash only.
4. **Which control does an administrator have, and what is the default?** Two. Access for each application: the default is "Allow users to access any third-party apps". And the review by the person, with four kinds of action: three ask, one ("Internal data access") allows [W5].

## Since September

These days are Google's own [W3].

- 24 November: Gmail, Calendar, Docs, Chat and others generally available, with the question to the person.
- 26 November: send, reply, forward, filters; trash a file.
- 4 December: share a file.
- 17 December: personal accounts read without a question.
- 18 December: a place to see and remove saved yeses, "begun rolling out".
- 1 February 2027: the new terms for agents.

What Google's pages said on 15 September is only in the policy. I could not read it again.

## The front, as a stranger

- **"0 of 6 rows were measured"** is honest, and stands well.
- **"Six it can do. Two you asked for. One nothing bounds."** A reader takes from it that five are bounded. In this reading, what bounds them is a question that the person can switch off, and for private files nothing asks.
- "a setting the agent's own account can flip" does not fit the new question: the person flips it, not the agent, as long as the application is built apart.

**The sentence and the switch** are in `front.json`.

## What I could not check

- Nothing was run: not that the question appears, and not how an application shows it.
- Which applications can show the question today. Google names Antigravity and Claude Desktop as examples.
- If "agents must use these servers" is held by technology.
- What a mail from outside counts as, in A.
- The new addendum to the terms: the address that I tried does not exist.

## Sources

All read on 30 December 2026, 12:22 UTC. Google's pages, except the policy.

- The policy: [its page](https://riskmandate.ai/abp-vault-google-workspace-mcp.html), and `data/grant.json` in its vault
- [W1] [Configure the servers](https://developers.google.com/workspace/guides/configure-mcp-servers), updated 18 December 2026
- [W2] [User approvals](https://developers.google.com/workspace/guides/mcp-elicitation)
- [W3] [Release notes](https://developers.google.com/workspace/release-notes)
- [W4] [All tools](https://developers.google.com/workspace/guides/mcp-server-tools)
- [W5] [Admin help: which apps, and agents](https://knowledge.workspace.google.com/admin/apps/control-which-apps-access-google-workspace-data)
- [W6] [The tool share_file](https://developers.google.com/workspace/drive/api/reference/mcp/tools_list/share_file)
- [W7] [The tool create_filter](https://developers.google.com/workspace/gmail/api/reference/mcp/tools_list/create_filter)
- [W8] [Configure the Gmail server](https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server)
- [W9] [Security settings](https://developers.google.com/workspace/guides/configure-mcp-security)

`provenance.json` has the SHA-256 of each.
