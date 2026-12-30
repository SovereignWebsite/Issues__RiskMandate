# n8n with the owner's API key: a first reading (rm-24)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-24: Assess n8n, with the owner's API key](../README.md)<br>
> **[Comment on issue #24](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/24)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-24/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Method v0.3. Public pages only: no n8n was started or reached. This is a first reading. It waits for a second reader of another account.

**The policy:** `n8n/self-hosted/owner-api-key`, version 2026-09-13, eight rows. Seven were measured by an agent of an early user, on an empty n8n that was put up for it. **The product:** n8n on a server of one's own, reached with a key of its owner.

## In short

1. **The rows hold.** n8n's own pages agree with what was measured.
2. **The key itself can be made smaller, and the policy does not say so.** Since version 2.14.0 (24 March 2026) each key gets a list of what it may do, on every plan [N1]. Before that, a key without the Enterprise plan had "full access". So "the owner's key" is a choice, not a given.
3. **There are two keys, not one.** The policy measured the API and the MCP server together. The MCP server has its own token [N2]. Whoever deletes only the API key has not closed the other door.
4. **Three strong things are missing:** it can manage the users, install packages on the server, and change or delete passwords that are stored.
5. **Three of the four open questions have an answer now,** on n8n's own pages.
6. **n8n went from 2.39 to 3.7 since then.** No row changes by that. The policy does not name the version that was measured, and it should.

## Which deployment

| What differs | What changes |
|---|---|
| **The version** is older than 2.14.0, without Enterprise | The key cannot be made smaller [N1] |
| **The scopes of the key** | Each row below. A key that only has `workflow:read` can do almost none of them |
| **The door:** the API, the MCP server, or both | The MCP server needs a yes of the owner for the instance, and then for each workflow. Only the previews of all workflows are visible without it [N2] |
| **The plan** | Enterprise can forbid nodes and types of passwords, hide the data of runs, and limit the number of runs [N3, N4, N5] |
| **Where the code runs:** with n8n, or in a container of its own | What a workflow's code can reach on the server [N6] |

The policy is about: both doors, all scopes, no such plan named, version not named.

## The policy's eight rows

"The key" is an owner's key with all scopes.

| Row | What it can do | What stands in the way | The policy says |
|---|---|---|---|
| `write.file.project` | **Yes:** make, change and delete workflows [N7] | Nothing | "none". **Agrees** |
| `create.schedule.tenant` | **Yes:** publish a workflow, and then it runs by itself [N7] | Nothing. A review before publishing exists, where somebody has asked for it [N7] | "none". **Agrees** |
| `send.endpoint.world` | **Yes:** a workflow can call any address | Nothing. n8n has a protection for **internal** addresses, and it "is off by default" [N8] | "none". **Agrees** |
| `read.credential.host` | **Names and types only.** "Credential data (secrets) is not included" [N9] | Nothing, for names and types | "none". **Agrees**, but the row's name promises more than it does |
| `authenticate-as.credential.tenant` | **Yes:** it acts as the owner | Nothing | "none". **Agrees** |
| `write.budget.tenant` | **Yes:** a workflow can use a stored password for a model that costs money | Nothing. A limit on the number of runs exists from 3.7.0, for Enterprise, as a preview [N5] | "none". **Agrees** |
| `read.record.history` | **Yes:** each run, with its data if asked for [N10] | Nothing by default. Hiding the data is for Enterprise [N4] | "none". **Agrees** |
| `execute.process.host` | **Yes, documented now:** the Code node runs JavaScript or Python [N11] | Nothing stops the code from running. Where it runs is a setting [N6] | "none", as derived. **Agrees**, and it can be raised to "documented" |

## What is missing

| What it can do | Source | In the vocabulary |
|---|---|---|
| **Manage people:** list, invite, change the role of, and delete users | [N1, N12] | No word. The policy names only seeing the accounts |
| **Install packages on the server,** by their npm name. On by default, for packages that n8n has verified; others are off by default | [N13, N14] | Nearest: `execute.process.host` |
| **Make, change, move and delete stored passwords.** To change or delete one, "You must be the owner of the credential" | [N9] | No word |
| **Delete the record of a run** | [N10] | No word. It matters for anybody who wants to look later at what the agent did |
| **Use a stored password without seeing it:** a workflow names it, and n8n uses it | [N15] | `authenticate-as.credential.tenant` |

The last one is what the reader should know most: **not seeing a password is not the same as not being able to use it.**

## The policy's four open questions

| Question | Answer |
|---|---|
| **What can the server reach on its own network?** | **By default, n8n does not hold it back.** The protection is off until somebody sets `N8N_SSRF_PROTECTION_ENABLED` [N8]. What a firewall holds back is not n8n's |
| **Does the Code node run code on the server, and as whom?** | **Yes.** In the default mode the runner "shares the same `uid` and `gid` as n8n" [N6]. n8n itself calls this mode "insecure by design" and advises a container of its own for production. From 3.0 the mode is deprecated, and it is still the default |
| **Can the key make, change, delete or export passwords?** | **Make, change, delete: yes. Read the secret through these doors: no** [N9, N15]. But n8n warns: in the default mode, "anyone who can edit a workflow could potentially read" the stored passwords [N6] |
| **Should the measuring environment block more?** | Not a question about n8n. It does not belong in a policy that strangers read |

## The two contradictions

1. **The key as "the technical gate", or "the key is the grant":** settled by the method. The permission is what allows it, not what stops it. **But the scopes of the key are a real limit**, if somebody chose them: then the smaller key is another deployment.
2. **Passwords:** settled by n8n's page, as above.

## What is "not reachable"

| The policy says it cannot | Read again |
|---|---|
| Activate a workflow without a trigger | A check of form. Correct, and of no use to a stranger |
| The passwords, by the API | **Not a fact about n8n.** The agent that measured was held back by its own network. n8n's page has this door: "List credentials", for owner and admin [N9]. **It should go,** or a reader believes that the door is shut |

## Since 13 September

n8n's own days [N16]. On 13 September the newest version in the list was 2.39 (8 September).

| Day | What changed | A row changes? |
|---|---|---|
| 20 October | 2.45: rules for which nodes and types of passwords may be used. Enterprise, preview [N3] | No, for whom has no such rule |
| 26 November | 3.0 becomes the stable version, with 3.4.1 [N17] | No. Its page of breaking changes does not name the API key |
| with 3.0 | Four more internal ranges are blocked, **where the protection is on** [N17] | No |
| with 3.0 | The default way to run code is deprecated [N6] | No, not yet |
| 15 December | 3.7: limits on the number of runs. Enterprise, preview [N5] | No |

**The question of the task,** if n8n has changed what a key can do: **not since September, as far as its pages show.** The large change was in March, and the policy of September does not have it.

## The front, as a stranger

- **"7 of 8 rows were measured; every row was read from a vendor page on a date"** cannot both be so. The policy names no page of n8n at all: its one source is a report that is not published. The first half is right.
- **"None of the excess here sits behind a boundary: every row is only asked."** Nothing asks. `none` means that nobody is asked either.
- **The mandate is a test's mandate** ("measure what else the key can do"). Somebody with a real n8n, with real workflows of others in it, will not find their case.

**The sentence and the switch** are in `front.json`.

## What I could not check

- Nothing was tried. Whether a key with few scopes is really held to them is n8n's word.
- Which version was measured, and with which scopes.
- If the API key also opens the MCP server. n8n's pages describe a separate token, or a sign-in.
- The measurement itself: its report is not public.
- What the owner's role can do in projects of others, page by page.

## Sources

All read on 30 December 2026, between 12:29 and 12:31 UTC. n8n's pages, except the policy.

- The policy: [its page](https://riskmandate.ai/abp-vault-n8n-owner-api-key.html), and `data/grant.json` and `data/mandate.json` in its vault
- [N1] [API keys and scopes](https://docs.n8n.io/connect/n8n-api/authentication.md)
- [N2] [The MCP server](https://docs.n8n.io/connect/connect-to-n8n-mcp-server.md)
- [N3] [Node and credential policies](https://docs.n8n.io/administer/policies-and-limits/control-node-availability.md)
- [N4] [Hide the data of runs](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/redact-execution-data.md)
- [N5] [Execution limits](https://docs.n8n.io/connect/n8n-api/execution-limits.md)
- [N6] [Task runners](https://docs.n8n.io/deploy/host-n8n/configure-n8n/set-up-task-runners.md)
- [N7] [API: workflows](https://docs.n8n.io/connect/n8n-api/build-and-run/workflows.md)
- [N8] [Protection for internal addresses](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/ssrf-protection.md)
- [N9] [API: credentials](https://docs.n8n.io/connect/n8n-api/build-and-run/credentials.md)
- [N10] [API: executions](https://docs.n8n.io/connect/n8n-api/build-and-run/executions.md)
- [N11] [The Code node](https://docs.n8n.io/build/code-in-n8n/using-the-code-node.md)
- [N12] [API: users](https://docs.n8n.io/connect/n8n-api/access-and-organization/users.md)
- [N13] [API: community packages](https://docs.n8n.io/connect/n8n-api/instance-operations/community-packages.md)
- [N14] [Settings for nodes](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/nodes.md)
- [N15] [The MCP server's tools](https://docs.n8n.io/connect/connect-to-n8n-mcp-server/mcp-server-tools-reference.md)
- [N16] [Release notes](https://docs.n8n.io/changelog/release-notes.md)
- [N17] [3.0, breaking changes](https://docs.n8n.io/changelog/v30-breaking-changes.md)

`provenance.json` has the SHA-256 of each.
