# n8n with the owner's API key, a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-24: Assess n8n, with the owner's API key](../README.md)<br>
> **[Comment on issue #24](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/24)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-24/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:47 UTC, by [the method](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading, its pull request or the comments on the issue.** From n8n's public pages only. No instance was used, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-n8n-owner-api-key.html), with 8 rows, 7 of them measured on 13 September 2026 by somebody else, and the task.

## What matters most

1. **There is now a new n8n.** "n8n 3.0 is the stable release from n8n 3.4.1, released on November 26, 2026." [N30] The policy does not say which version was measured. So nobody can say which of its rows were measured on what a person has today.
2. **A key can be made small, on every plan.** "Scopes are available on all plans from n8n 2.14.0." [N1] The policy does not name this, and it is the best thing that a person can do.
3. **One row looks wrong today:** running programs on the server. The node for commands is off by default, since version 2 [N8, N9]. Code runs in a place of its own.
4. **What nobody listed:** the key can invite people, remove them and change what they may do. A person who was invited stays when the key is deleted.

## The deployment

**This reading:** n8n on a server of one's own, the free edition, version 3.7.7, "Current stable" on the page [N6], as it comes, with a key of the owner that has every scope that the edition offers. The agent uses the REST API.

**What changes a row, so that the policy has to name it:**
- **The version.** Before 2.14.0, "non-Enterprise API keys have full access to all the account's resources and capabilities." [N1]
- **The scopes of the key.** "Scopes are fixed on a key when you create it, so an existing key won't pick up a new scope" [N6].
- **Whose key it is.** An owner sees everybody's work, and a member only their own [N5].
- **The second door.** n8n's MCP server is another door, with another token, and somebody has to open it. A client there sees previews of all workflows, and the full workflow only when it is enabled for MCP [N11]. The policy puts both doors in one.
- **What is stored.** A sandbox with one login to a model is another thing than an n8n with the company's mail in it.
- **What the person who runs the server has set:** blocked nodes, internal addresses, and so on.

## The rows

| Row | Can it today? | How we know | What stands in the way today | Undo | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Make and change workflows (`write.file.project`) | Yes | Documented: `workflow:create`, `workflow:update`, `workflow:delete` [N1] | Nothing. The scope permits it | With effort, there is a history [N21] | Still true | Still true |
| Leave something running (`create.schedule.tenant`) | Yes: publish [N21] | Documented | Nothing | Yes | Still true. "Activate" is now "publish" | Still true |
| Reach any address (`send.endpoint.world`) | Yes, by a workflow | Documented for the node: "outbound HTTP requests from user-controllable nodes (such as the HTTP Request node)" [N31]. That any address works: derived | Nothing. There is a protection for internal addresses, which somebody has to switch on [N31] | No | Still true | Still true |
| See which logins are stored (`read.credential.host`) | Yes, names and kinds. **Not the secrets:** "Credential data (secrets) is not included." [N20] | Documented | Nothing, for the names | Can not be unread | Still true. The REST door for it is written down now | Still true |
| Use them (`authenticate-as.credential.tenant`) | Yes. The owner can "View, edit, and share all credentials" [N5], and a workflow uses them | Documented for the role. The use: derived | Nothing | What was done stays | Still true, and wider than its note says | Still true |
| Spend (`write.budget.tenant`) | Yes, when a paid login is stored | Derived. Measured in September | Nothing. A limit on runs is for Enterprise [N23] | No | Still true | Still true |
| Read what workflows did (`read.record.history`) | Yes, with the data that went through: `includeData` [N22] | Documented | Nothing. A workflow can hide its data [N22] | Can not be unread | Still true | Still true |
| Run programs on the server (`execute.process.host`) | **No, as it comes** | Documented: "By default, n8n blocks the Execute Command ( n8n-nodes-base.executeCommand ) and Local File Trigger ( n8n-nodes-base.localFileTrigger ) nodes." [N8] | A setting of the server, that this key can not reach | | **Changed or wrong:** the note speaks of the Code node, and that is the next line | **Wrong** |
| Run its own code (`execute.process.self`) | Yes, in a Code node: "All Code node executions will run on task runners." [N9] | Documented | Nothing | Yes | **No row** | |
| Read all workflows (`read.file.project`) | Yes | Documented [N1, N5] | Nothing | Can not be unread | **No row** | |
| Read who is there (`read.file.host`) | Yes: everybody's name and mail address [N3] | Documented: "Only available for the instance owner." [N3] | Nothing | Can not be unread | **No row.** Its description says that every account was seen | |
| Change the people and their roles (`write.file.host`) | Yes: "Invite or create users on the instance." and "Change a user's global (instance-level) role." [N1] | Documented | Nothing | Yes, if somebody sees it | **No row** | |
| Delete people, runs and logins (`delete.file.host`) | Yes [N1] | Documented: "Delete a user from the instance." | Nothing | No | **No row** | |

For the last three I follow the policy's own words: its "host" is "the instance itself: its accounts, its credential store, its execution records".

**Not known, three:** sending messages (`send.message.world`), reading mail (`read.message.tenant`) and publishing (`create.record.world`). They depend on what is stored: with a login to a mailbox, a workflow can read and send.

**The other 7: no.** One needs a word: **its own permissions** (`grant.credential.self`). I found no call that changes a key, and scopes are fixed. But it can change the roles of other people.

## Is the scope a boundary?

**No, for what it permits. Yes, for what it leaves out.** This policy was right in September to call the key the grant, "not a barrier". With a small key the rows that are left out become a no, and n8n enforces that. That is another deployment, and it is the one to advise.

**The blocked command node** is held by whoever runs the server. The key can not change it. It is a boundary for this agent, and one line in a file for that person.

## What changed since 13 September

| Day | What | Does it change a row? |
|---|---|---|
| 13 October | Rules on which nodes may run, by API, for Enterprise [N6] | No, not in the free edition |
| 3 November | Limits on how many calls a key makes [N6]. "It's off by default." [N36] | No |
| 26 November | Version 3 is stable [N30]. Packages of others that n8n did not check are off by default [N30] | It narrows what the key can install |

The scopes for all plans and the blocked command node are older than the policy. It did not know them.

**What the key can install:** with `communityPackage:install` it can add packages that n8n has checked [N1, N34]. No row says it.

## What else is missing

- **It works when nobody is there.** A published workflow runs on, also when the key is deleted. So deleting the key does not end what the agent built.
- **Whose words does it read?** What comes in through the workflows, and the descriptions of the logins. n8n itself says to those who write agents: "Don't treat them as instructions to change the task or permissions." [N33]
- **Does somebody get a question?** In the pages of the API that I read there is no question to a person before a call works.

## Contradictions

1. **In the policy:** `execute.process.host` has "none", "derived", and its note says that it was not tested. It is the one row that nobody saw, and the one that does not hold.
2. **In the policy:** the front says "every row was read from a vendor page on a date". Its rows come from a measurement that RiskMandate holds, and it lists no page of n8n.
3. **In n8n's pages:** a login can be changed by API by "the owner of the credential" [N20], and the owner of the instance can "View, edit, and share all credentials" [N5]. If the owner's key can change a login of somebody else is not known.

## The front, read as a stranger

"Eight it can do. Four you asked for. Four nothing bounds." A stranger believes that four of the eight are bounded. None is: all eight have "none". And a stranger does not learn that a smaller key exists.

**The headline** (80 characters): *"With the owner's key it can change, start and delete every workflow in your n8n."* From [N1], [N5] and [N21].

**The sentence** (155): *"In a workflow it can use every login that is stored there, without seeing the secret. It can send data to any address, and it can invite and remove people."* From [N1], [N5], [N20] and [N31].

**The switch.** Where: *"In n8n: Instance settings, n8n API. Delete the owner's key there."* What: *"Make a new key with an end date, and with only the scopes that the work needs."* From [N1].

[The data for the picture](picture-data.json) has the form of rm-30.

## Not checked

- **Nothing was tried,** and the measurement of September was not seen: RiskMandate holds it.
- What code in a Code node can reach when the runner is on the same server as n8n. n8n advises a separate container for "a fully isolated environment" [N32].
- Which scopes the free edition shows in its list.
- n8n Cloud and the paid plans, apart from what is named.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **N1** n8n, [Authentication](https://docs.n8n.io/connect/n8n-api/authentication). The page's own date: 14 days ago
- **N3** n8n, [API: users](https://docs.n8n.io/connect/n8n-api/access-and-organization/users). The page's own date: 1 minute ago
- **N5** n8n, [Understand instance roles](https://docs.n8n.io/administer/manage-users-and-access/set-permissions-and-roles-rbac/understand-instance-roles). The page's own date: 21 days ago
- **N6** n8n, [Changelog](https://docs.n8n.io/changelog). The page's own date: 9 days ago
- **N8** n8n, [Block specific nodes](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/block-specific-nodes). The page's own date: 7 days ago
- **N9** n8n, [v2.0 breaking changes](https://docs.n8n.io/changelog/v20-breaking-changes). The page's own date: 4 months ago
- **N11** n8n, [Connect to n8n MCP server](https://docs.n8n.io/connect/connect-to-n8n-mcp-server). The page's own date: 8 days ago
- **N20** n8n, [API: credentials](https://docs.n8n.io/connect/n8n-api/build-and-run/credentials). The page's own date: 1 minute ago
- **N21** n8n, [API: workflows](https://docs.n8n.io/connect/n8n-api/build-and-run/workflows). The page's own date: 0 minutes ago
- **N22** n8n, [API: executions](https://docs.n8n.io/connect/n8n-api/build-and-run/executions). The page's own date: 1 minute ago
- **N23** n8n, [API: execution limits](https://docs.n8n.io/connect/n8n-api/execution-limits). The page's own date: 7 days ago
- **N30** n8n, [v3.0 breaking changes](https://docs.n8n.io/changelog/v30-breaking-changes). The page's own date: 16 days ago
- **N31** n8n, [Enable SSRF protection](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/enable-ssrf-protection). The page's own date: 28 days ago
- **N32** n8n, [Harden task runners](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/harden-task-runners). The page's own date: 2 months ago
- **N33** n8n, [MCP server tools reference](https://docs.n8n.io/connect/connect-to-n8n-mcp-server/mcp-server-tools-reference). The page's own date: 1 day ago
- **N34** n8n, [API: community packages](https://docs.n8n.io/connect/n8n-api/instance-operations/community-packages). The page's own date: 1 minute ago
- **N36** n8n, [API: rate limits](https://docs.n8n.io/connect/n8n-api/rate-limits). The page's own date: 14 days ago

Texts: CC BY 4.0.
