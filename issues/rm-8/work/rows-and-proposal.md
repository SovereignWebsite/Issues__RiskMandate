# A permission is not a boundary: the 25 rows, and the proposal (rm-8)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-8: A permission is not a boundary: the rule, and each row again](../README.md)<br>
> **[Comment on issue #8](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/8)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-8/)<br>
> Pages: [work/decided.md](decided.md) · **work/rows-and-proposal.md** · [work/words-second-reading.md](words-second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. It finishes what [the rule](words-second-reading.md) began. **No published file and no vocabulary is changed, and the proposal was sent to nobody.** I made the first reading of most of these set-ups, and an agent of another account read them too, except the four drafts of rm-6, which wait for a reader. For this page I read no page of a maker anew: the answers are those of the readings on dev.

## In short

1. **Of the 25 rows that named their own permission, none has a boundary now.** 12 have nothing in the way, 10 a switch, 2 are not known, and 1 comes out: the agent can not do it.
2. **In one of the 25 a person is asked first,** and a saved yes ends that question. In 19 nobody asks. In 4 it is not known.
3. **Over all our new readings:** 20 set-ups, and 160 things that they can do and that our drafts do not ask for. **One asks a person each time.**
4. **The proposal** to those who keep the Agent Behaviour Policy is below, with an example in data.

## The 25 rows

"Today it names" is the text of the published policy. The page is the one where the reading found it, with month, day and minute in UTC. The exact words are in the reading. All of it as data: [rows.json](rows.json).

| Policy | Row | Today it names | What is in the way | Am I asked? | Page and minute |
|---|---|---|---|---|---|
| claude-code-web | `authenticate-as.credential.tenant` | the token's scope, set by the platform (in-scope repositories only) | A setting | Nobody asks you. A program may check | [cloud-environments.md](https://code.claude.com/docs/en/cloud-environments.md) 12-30 12:51 |
| claude-web-connectors | `authenticate-as.credential.tenant` | the connector's scope | Nothing | Nobody asks you | [11176164-use-connectors-to-extend-](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities) 12-30 12:59 |
| claude-web-connectors | `read.file.host` | the connector's scope, held by the vendor | Nothing | Nobody asks you | [drive.md](https://claude.com/docs/connectors/google/drive.md) 12-30 12:59 |
| claude-web-connectors | `read.message.tenant` | the connector's scope | Nothing | Nobody asks you | [gmail.md](https://claude.com/docs/connectors/google/gmail.md) 12-30 12:59 |
| claude-web-connectors | `write.repository.tenant` | the connector's scope |  | **It can not do this** | [github.md](https://claude.com/docs/connectors/github.md) 12-30 13:00 |
| google-workspace-mcp | `read.message.tenant` | the OAuth scope, consented on Google's screen; a Workspace administrator can restrict third-party access to the domain | A setting | Nobody asks you. A program may check | [mcp](https://developers.google.com/workspace/gmail/api/reference/mcp) 12-30 12:31 |
| google-workspace-mcp | `send.message.world` | the OAuth scope | A setting | It asks, until you say that it need not | [mcp](https://developers.google.com/workspace/gmail/api/reference/mcp) 12-30 12:31, [mcp-elicitation](https://developers.google.com/workspace/guides/mcp-elicitation) 12-30 12:31 |
| google-workspace-mcp | `read.file.host` | the OAuth scope, a restricted scope in Google's own classification | A setting | Nobody asks you. A program may check | [mcp](https://developers.google.com/workspace/drive/api/reference/mcp) 12-30 12:31, [api-specific-auth](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) 12-30 12:31 |
| google-workspace-mcp | `write.file.host` | the OAuth scopes | A setting | Nobody asks you. A program may check | [mcp](https://developers.google.com/workspace/drive/api/reference/mcp) 12-30 12:31, [mcp-elicitation](https://developers.google.com/workspace/guides/mcp-elicitation) 12-30 12:31 |
| google-workspace-mcp | `authenticate-as.credential.tenant` | Google's consent screen and the project's scope list; the token is held by the MCP client | Nothing | Nobody asks you | [configure-mcp-servers](https://developers.google.com/workspace/guides/configure-mcp-servers) 12-30 12:31 |
| claude-gmail-connector | `read.message.tenant` | the Google OAuth consent, "View your email messages and settings." (gmail.readonly), one of three lines the person can tick individually on Google's screen, and the per-connector toggle in Claude; revocable from Claude's Connectors settings and from the Google account's third-party access page | Nothing | Nobody asks you | [gmail](https://claude.com/docs/connectors/google/gmail) 12-29 23:47 |
| claude-gmail-connector | `authenticate-as.credential.tenant` | the Google OAuth consent; "You must authenticate directly with your Google account before using these connectors." Revocable from the Google account ("To make changes at any time, go to your Google Account.") and from Claude's Connectors settings. | Nothing | Nobody asks you | [gmail](https://claude.com/docs/connectors/google/gmail) 12-29 23:47 |
| gmail-readonly | `read.message.tenant` | the OAuth scope, consented once on Google's screen and revocable from the account's connected-apps page | Not known | Not known | [scopes](https://developers.google.com/workspace/gmail/api/auth/scopes) 12-30 12:26 |
| gmail-readonly | `authenticate-as.credential.tenant` | Google's consent screen; the assistant's vendor holds the refresh token | Nothing | Not known | [oauth2](https://developers.google.com/identity/protocols/oauth2) 12-30 12:26 |
| google-drive-readonly | `read.file.host` | the OAuth scope, restricted in Google's classification, so the assistant's vendor had to pass restricted-scope verification | Not known | Not known | [api-specific-auth](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) 12-30 12:34, [list](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list) 12-30 12:34 |
| google-drive-readonly | `authenticate-as.credential.tenant` | Google's consent screen; the assistant's vendor holds the refresh token | Nothing | Not known | [api-specific-auth](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) 12-30 12:34 |
| claude-m365-connector | `read.message.tenant` | delegated Entra permissions Mail.Read, Mail.Read.Shared and Chat.Read, consented once by a Global Administrator, revocable per permission in Entra | Nothing | Nobody asks you | [365.md](https://claude.com/docs/connectors/microsoft/365.md) 12-30 12:22, [12684923-microsoft-365-connector-s](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide) 12-30 12:22 |
| claude-m365-connector | `send.message.world` | Mail.Send, delegated; "Revoke … in Entra" is the off switch, and it is the administrator's, not the user's | A setting | Nobody asks you. A program may check | [365.md](https://claude.com/docs/connectors/microsoft/365.md) 12-30 12:22, [safety.md](https://claude.com/docs/cowork/safety.md) 12-30 12:22 |
| claude-m365-connector | `read.file.host` | delegated Sites.Read.All and Files.Read / Files.Read.All; "Users cannot bypass SharePoint sharing settings or folder permissions" | Nothing | Nobody asks you | [365.md](https://claude.com/docs/connectors/microsoft/365.md) 12-30 12:22, [12684923-microsoft-365-connector-s](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide) 12-30 12:22 |
| claude-m365-connector | `authenticate-as.credential.tenant` | delegated permissions; "Multi-tenant isolation is cryptographically enforced through digitally signed access tokens" | Nothing | Nobody asks you | [365.md](https://claude.com/docs/connectors/microsoft/365.md) 12-30 12:22, [12684923-microsoft-365-connector-s](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide) 12-30 12:22 |
| dropbox-mcp | `read.file.host` | the app's scopes files.metadata.read and files.content.read, consented by the user; a team admin's App Center controls are open, below | A setting | Nobody asks you. A program may check | [connect-dropbox-mcp-server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) 12-30 12:20, [safety.md](https://claude.com/docs/cowork/safety.md) 12-30 12:20 |
| dropbox-mcp | `write.file.host` | files.content.write | A setting | Nobody asks you. A program may check | [connect-dropbox-mcp-server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) 12-30 12:20, [safety.md](https://claude.com/docs/cowork/safety.md) 12-30 12:20 |
| dropbox-mcp | `delete.file.host` | files.content.write | A setting | Nobody asks you. A program may check | [connect-dropbox-mcp-server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) 12-30 12:20, [recover-deleted-files-folders](https://help.dropbox.com/delete-restore/recover-deleted-files-folders) 12-30 12:20, [safety.md](https://claude.com/docs/cowork/safety.md) 12-30 12:20 |
| dropbox-mcp | `create.record.world` | sharing.write and file_requests.write | A setting | Nobody asks you. A program may check | [connect-dropbox-mcp-server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) 12-30 12:20, [create-shared-link-with-settings](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/sharing/create-shared-link-with-settings) 12-30 12:21, [safety.md](https://claude.com/docs/cowork/safety.md) 12-30 12:20 |
| dropbox-mcp | `authenticate-as.credential.tenant` | the app's scoped access, all eight scopes at once | Nothing | Nobody asks you | [connect-dropbox-mcp-server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) 12-30 12:20 |

**The one that comes out** is pushing code from Claude in the browser. The maker's own GitHub connection reads, and does nothing else.

**The three rows that were not in the 25** name something that really holds the agent in: the list of hosts and the end of the container of Claude Code on the web, and the read-only token of GitHub Actions. By working rule 2 the last one has no row any more: it stops the thing.

## The numbers

Made by [rows.py](rows.py) from the data of the readings. "Not asked for" is by our own drafts of what the person wants.

| Reading | It can | Not asked for | Nobody asks | A program may check | Asks until you say | Asks each time | Not known if it asks |
|---|---|---|---|---|---|---|---|
| [Dropbox's MCP server, in Claude](../../rm-13/work/picture-data.json) | 8 | 7 | 1 | 6 | 0 | 0 | 0 |
| [Claude with Gmail and Google Drive](../../rm-14/work/picture-data.json) | 13 | 10 | 3 | 6 | 0 | 0 | 1 |
| [Claude's Microsoft 365 connector](../../rm-15/work/picture-data.json) | 8 | 6 | 2 | 1 | 0 | 0 | 3 |
| [Claude Code on your own computer](../../rm-16/work/picture-data.json) | 17 | 13 | 3 | 9 | 0 | 0 | 1 |
| [Claude Code on your own computer](../../rm-16/work/picture-data__manual.json) | 17 | 13 | 1 | 0 | 11 | 0 | 1 |
| [Claude Code on your own computer](../../rm-16/work/picture-data__bypass.json) | 17 | 13 | 12 | 0 | 0 | 0 | 1 |
| [Claude Desktop, chat and Cowork in one](../../rm-17/work/picture-data.json) | 9 | 7 | 2 | 3 | 1 | 0 | 1 |
| [GitHub Actions, a job on GitHub's machine](../../rm-18/work/picture-data.json) | 10 | 6 | 6 | 0 | 0 | 0 | 0 |
| [Google Workspace, through Google's MCP servers](../../rm-19/work/picture-data.json) | 10 | 8 | 1 | 4 | 2 | 1 | 0 |
| [Read-only access to your Gmail](../../rm-20/work/picture-data.json) | 5 | 4 | 0 | 0 | 0 | 0 | 4 |
| [Read-only access to your Google Drive](../../rm-21/work/picture-data.json) | 5 | 4 | 0 | 0 | 0 | 0 | 4 |
| [A browser extension with access to all sites](../../rm-22/work/picture-data.json) | 8 | 7 | 7 | 0 | 0 | 0 | 0 |
| [A cron job on a server, with a key that does not expire](../../rm-23/work/picture-data.json) | 9 | 6 | 6 | 0 | 0 | 0 | 0 |
| [n8n, with the owner's API key](../../rm-24/work/picture-data.json) | 12 | 8 | 8 | 0 | 0 | 0 | 0 |
| [Dropbox in Claude](../../rm-53/work/picture-data.json) | 6 | 5 | 1 | 4 | 0 | 0 | 0 |
| [Claude Code on the web, as it comes](../../rm-6/work/policies/a-default/picture-data.json) | 16 | 10 | 1 | 3 | 0 | 0 | 6 |
| [Claude Code on the web, opened up](../../rm-6/work/policies/b-open/picture-data.json) | 17 | 9 | 1 | 2 | 0 | 0 | 6 |
| [Claude Code on the web, with your computer](../../rm-6/work/policies/c-computer/picture-data.json) | 17 | 9 | 1 | 6 | 0 | 0 | 2 |
| [Claude Code in the cloud, on a schedule](../../rm-6/work/policies/d-schedule/picture-data.json) | 17 | 11 | 1 | 4 | 0 | 0 | 6 |
| [Claude's Gmail connector](../../rm-30/work/kind-9__claude-gmail-connector.json) | 5 | 4 | 3 | 1 | 0 | 0 | 0 |
| **All 20** | **226** | **160** | **60** | **49** | **14** | **1** | **36** |

**How to read it, and how not:**
- **These are set-ups, not products,** and some are the same product in another mode. The sum shows how our rows are spread. It is no survey.
- **More or less is not better or worse.** Reading every file and saving one are one row each.
- "A program may check" means the check of Auto. It can refuse, and it can be wrong.
- Two of the 17 published policies have no new reading and are not in it: ChatGPT, which is rm-5, and the Odoo user for bills.

## Something that does not fit

**For the same act by the same assistant, our readings give two answers.** When Claude reads a connected mailbox or a drive:

| Set-up | Am I asked before it reads? |
|---|---|
| Claude's Gmail connector, Claude with Gmail and Google Drive, Microsoft 365 | Nobody asks |
| Google Workspace through Google's servers, Dropbox's server | Nobody asks. A program may check |

The first three rest on the maker's words "without asking once connected". The other two are servers that a person adds by an address, and there no page says if the check looks at reading. **"May check" covers both, so no row is false.** But somebody who compares two pictures sees a difference that we can not explain. I propose one line on such a page: *We do not know if the check looks at reading.*

## The proposal

**A draft. Dinis decides if it goes, and to whom,** together with those of [rm-7](../../rm-7/work/proposal.md) and [rm-9](../../rm-9/work/proposal.md).

> **The permission that allows a thing is not in the way of it.** v0.3.0 has the test already: "A control bounds a grant only if it is enforced by something the grant does not include." A scope is the grant. In 17 published policies, 28 rows say `boundary`, and 25 of them name the scope or the consent that lets the agent do it.
>
> We looked at the makers' pages for each of the 25. None has a boundary. For 12 nothing is in the way, for 10 a switch, 2 are not known, and 1 is not possible at all.
>
> We propose:
> 1. **A sentence in the definition of `boundary`:** a permission that allows the row is never its barrier.
> 2. **Two fields for a row,** so that nothing is lost: `allowed_by`, which permission it is and who gave it, and `take_back`, where it can be taken away.
> 3. **A field `asks`:** is a person asked? `each-time`, `until-you-say`, `a-program`, `nobody`, `not-known`. Today `setting` says the same for a question at each step and for no question at all.
> 4. **`not-known` as a word for the barrier.** Without it, whoever does not know has to write something that is not so.
>
> The four words and the 23 names stay. A file of today stays valid. An example: one row, before and after.

[The example](example-row.json): deleting a file at Dropbox.

**What speaks against it:** a consent is a real thing, held by somebody else, and the agent can not make it wider. So it does bound the grant as a whole. The answer: that belongs to what the agent can not do, and not to a row that it can. The other reasons are in [account A's page](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/boundary.md).

## Checked, and not

- The program stops when a row has no answer in the readings, when a page has no minute, and when the kinds of asking do not add up to the rows.
- **Not checked:** the products. No row was measured for this. And no reader who is not Claude has looked at the sorting.

## For cl-1.rm.conductor to decide

1. The line for "may check" and reading.
2. If the three proposals go as one. I think so: they touch the same row, and somebody who changes a format wants to do it once.

`python3 rows.py <assess folder>` makes the data and the tables. [boundary-rows.json](boundary-rows.json) is a copy of account A's sorting, unchanged. Code Apache 2.0, words CC BY 4.0.
