# Dropbox's MCP server: is the policy true today?

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-13: Assess Dropbox MCP server](../README.md)<br>
> **[Comment on issue #13](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/13)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-13/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

A first reading by cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026, by the method v0.2. For issue 13. No account was connected and nothing was tried. A second reader of another account has to write its own before it opens this one.

**The policy:** [dropbox/mcp-server/default](https://riskmandate.ai/abp-vault-dropbox-mcp.html), of 15 September 2026. Its grant.json has the SHA-256 `90b9428222dc4a272b338184a20f28dc9ec15ccb935c9fd5af92719610719794`.

**The sentence that matters:** this can send a document of yours to somebody for signature, and the policy does not say so. Dropbox says that you confirm it first. The policy's five rows are still things that it can do, but for none of them is a boundary named.

**What a person can do:** connect it only where every file may be read. In the assistant, block the tools that change, share and send. When you stop, disconnect it in Dropbox too.

## 1. There are two deployments, not one

| | The server, with any assistant | Dropbox's connector in Claude |
|---|---|---|
| Address | `mcp.dropbox.com/mcp` [D1] | `mcp.dropbox.com/claude_app_mcp` [A1] |
| Permissions | Eight, which you switch on in an app of your own. For Claude, ChatGPT, Cursor and Codex: "No additional setup is needed" [D1] | Seven sentences on the consent screen. They cover the same things [D2] |
| Tools | 25 for files, and more for Dropbox Sign and Dropbox Paper [D1] | 19 [A1] |

The policy describes the first. Most people who read it will have the second. **The mode of the assistant belongs to both,** and the policy does not name it.

## 2. The five rows

"Undo" and "shown to somebody" are two answers.

| Row | Can it today, and how we know | What stands in the way | Undo; shown to somebody | Against the policy: what it can do | Against the policy: what stands in the way |
|---|---|---|---|---|---|
| `read.file.host` | **Yes, documented.** "Extract text from PDFs, Word documents, and other text representable files" [D1]. Since the policy's list: also the text of audio and video, and of scans | Your own rights in Dropbox: "Claude only works with files you already have access to" [A1]. No page that I read gives a way to keep it to one folder | No; the assistant's maker gets it | **Still true, and wider** | **Wrong.** The two permissions named are what lets it read |
| `write.file.host` | **Yes, documented.** Create, copy, move. And "Restore the contents of an older file revision", which can "replace an existing file at the destination path" [D1]. In Claude it can "save your edits back to the original Dropbox file", with file transfers on [D2] | The approval of the assistant, where it asks. Not known for each assistant | With effort, inside the recovery time; no | **Still true, and wider** | **Wrong,** the same |
| `delete.file.host` | **Yes, documented.** "Move one or more files or folders to Deleted files." [D1] | The same. Deleting for ever is not in its list of tools | **For some time:** 30, 180 or 365 days, by plan [D3]; people who share a folder may see it, not checked | **Still true.** "Undo: no" is too hard | **Wrong,** the same |
| `create.record.world` | **Yes, documented.** A shared link, and a file request | The same. Who can open the link: the pages disagree, see 4 | The link can be removed, and what was seen can not; **yes** | **Still true** | **Wrong,** the same |
| `authenticate-as.credential.tenant` | **Yes, documented.** "All actions use your authenticated Dropbox account" (said of Paper) [D1] | You can disconnect it [D4]. A team's admin can block it, and "Blocking apps doesn't disconnect team members who are already connected" [D5] | No; what it does carries your name | **Still true** | **Wrong.** "All eight scopes at once" is also not on the page |

**None of the five has a boundary in the policy,** by its own rule: "a key that permits a thing is not what stops it". So the front's sentence "Four of the four excess rows here sit behind a boundary" is not supported. All four belong in the list of things with nothing named that stops them.

**What could be written there today:** for a team, the admin's block, for whoever is not connected yet. For anybody, Claude's setting for each tool ("To turn a tool off, select Blocked", in Anthropic's pages for its Google connectors; not checked for this one).

## 3. What is missing

**From the list of tools** [D1]

| What | Capability | Stops it today? |
|---|---|---|
| **Send a document for signature, remind, cancel** [D6] | `send.message.world` | Dropbox: "You'll need to review and confirm certain actions before they're completed, including sending signature requests". Who enforces that, the server or the assistant, is not known |
| **Invite up to 25 people by email** with a link | `send.message.world` too: the policy has the tool, under `create.record.world` only | Not known |
| Restore a file, or rewind a whole folder | `write.file.host`. A rewind takes back other people's work as well, in a shared folder: my reasoning, not on the page | Not known |
| See who changed, moved and deleted what | `read.record.history` is the nearest | Nothing named |
| Paper: write, comment, resolve, delete text | `write.file.host`. For a comment that colleagues read, no word fits well | Nothing named. Claude Code, Cursor and Codex only |

**A signature is not in the vocabulary.** `authenticate-as.credential.signing` is about commits. No page says that it can sign for you: it can ask others to.

**The other capabilities:** no tool in the list for programs, keys, browser, code, schedules or its own permissions. Money: not known, a signature request may count against a plan.

**The three questions**
1. **Does it work when nobody is there?** The server does not decide that. Claude and ChatGPT both have scheduled tasks. Not known if this one can be used in them.
2. **Whose words does it read?** Anybody's. With a file request, "Anyone can send a file to you, whether they have a Dropbox account or not." [D7] So a stranger can put a text into a folder that the assistant reads, and the same assistant can send. The policy says only "mixed".
3. **Where does it stay?** In the chat, by the rules of the assistant. A download link is "temporary, single-use" [D1].

## 4. Contradictions

**Between the maker's pages**
1. **Who can open a link?** For Claude: "Recipients must request access before they can view the content." [D2] For the API: "If no settings are given then the default visibility is RequestedVisibility.public", and a team's settings may change that [D8]. The page of the server does not say. **Until it is known: look at the link before you send it.**
2. **Signatures in Claude.** Dropbox says that the plugin can do it [D2]. The 19 tools that Anthropic lists have none for it [A1].

**Inside the policy**
3. "Not reachable: permanent deletion", and "undo: no" for deleting. Each is right for a different day.
4. The words "can recreate a deleted file or replace an existing file at the destination path" are quoted for Copy. On today's page they stand under RestoreFileRevision, a tool that the policy does not list. If the page was different in September, or was misread, is not known.
5. "There is no folder-scoped variant". Dropbox has a kind of access for one folder only, "App Folder" [D4]. The server's page tells you to choose "Full Dropbox". If it would work with the other is not known.

## 5. The policy's four open questions

| Question | Answer today |
|---|---|
| Who can open a link that it makes? | **Open, and now a contradiction:** see 4 |
| How long can a deleted file be recovered? | **Answered.** Basic, Plus and Family 30 days; Professional, Essentials, Standard and Business 180; Advanced, Business Plus, Enterprise and Education 365 [D3] |
| Can an admin block it, and what is the default? | **Half.** Yes, all apps or one [D5]. The default is not on that page |
| Can it change a file that is there? | **Yes,** by restoring an older version over it, and in Claude by saving edits to the original [D1, D2] |

## 6. The front, read as a stranger

"Five it can do. One you asked for. Zero nothing bounds." I would believe that something stops the other four. Nothing is named that does.

**I would write:** "It can read, change, move, delete and share everything you can open in Dropbox, and send documents for signature. The policy names nothing that stops it. Your assistant may ask you first."

## 7. "Since September": what can be said

- The server's page says "Updated Sep 30, 2026", which is after the policy. What changed that day it does not say. **So "today", and not "since", for the new tools.**
- Dropbox's page about Claude says "Updated Dec 17, 2026". Anthropic's page says that the connector was listed in June 2026.

## 8. Not checked

- What the consent screen shows, and if you can say yes to a part of it.
- Claude's settings for each tool of this connector, and what each assistant asks before it acts.
- The code of Dropbox's plugin: its repository is on GitHub, and is not among those that this session may read.
- ChatGPT, Cursor and Codex, beyond what Dropbox says of them.

## Sources

Read 30 December 2026, 12:15 UTC. SHA-256 of each: [provenance.json](provenance.json).

- [D1] [How to connect the Dropbox remote MCP server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server), updated 30 September 2026
- [D2] [Connect Dropbox to Claude](https://help.dropbox.com/integrations/connect-dropbox-to-claude), updated 17 December 2026
- [D3] [Recover deleted files](https://help.dropbox.com/delete-restore/recover-deleted-files-folders), updated 11 December 2026
- [D4] [Third-party apps](https://help.dropbox.com/integrations/third-party-apps)
- [D5] [Manage apps for your team](https://help.dropbox.com/integrations/app-integrations), updated 22 October 2025
- [D6] [Dropbox Sign with the server](https://help.dropbox.com/integrations/dropbox-sign-mcp-remote-server), updated 27 October 2026
- [D7] [File requests](https://help.dropbox.com/share/create-file-request)
- [D8] [API: create a shared link with settings](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/sharing/create-shared-link-with-settings)
- [A1] [Dropbox in Claude's marketplace](https://claude.com/marketplace/plugins/dropbox-connector)
- The policy: the vault at its own data, read 00:10 UTC, and its page, 12:15 UTC
