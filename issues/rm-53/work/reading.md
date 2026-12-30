# Dropbox in Claude's directory, a first reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-53: Assess the Dropbox connector in Claude's directory](../README.md)<br>
> **[Comment on issue #53](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/53)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-53/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:30 UTC, by [method 0.3](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **If you are the second reader, write your own before you go on.** From the makers' pages only. No account was connected, and nothing was tried.

There is no behaviour policy for this one on the site. The nearest is [the one for Dropbox's MCP server](https://riskmandate.ai/abp-vault-dropbox-mcp.html), which both of us have read for [rm-13](../../rm-13/README.md).

## What matters most

1. **It can delete, and the page that explains it to people does not say so.** `delete` is in the list of tools [A1]. Dropbox's page about Claude speaks of finding, organising, saving, links and file requests, and the permission reads "This permission lets Claude save Claude-generated text to Dropbox and organize Dropbox content when you ask it to." [D1]
2. **Whether Claude asks first depends on the mode.** In Auto, a tool at "Needs approval" "Runs without asking you, unless an automated check flags the action as risky." [A2]
3. **It is less than the MCP server.** 19 tools. None restores a file, reads the activity of the account, or is for Dropbox Sign.
4. **For links, Dropbox gives a clear answer for this product,** and a good one: "Recipients must request access before they can view the content." [D1]
5. **If it can send a document for signature is not known.** The makers' pages do not fit together.

## The deployment

**This reading:** the connector "Dropbox" from Claude's directory, at `https://mcp.dropbox.com/claude_app_mcp` [A1], on claude.ai, with a Pro, Max or Ultra plan, in Auto, each tool as it comes, and file transfers on, as they are on these plans [A6].

**Others, not read here:**
- **The plugin "Dropbox",** for Cowork and Claude Code. It has another page in the marketplace, version 1.0.1 of 9 November 2026: one connector at mcp.dropbox.com and six skills [A7]. One skill is for cleaning up, "deleting only after explicit review". That is a rule in words, and the connector alone does not have it.
- **Team and Enterprise:** an owner has to allow the connector, and file transfers are off until an owner turns them on [A6].
- **Auto-connect** for a company: "They don’t need to log in to Dropbox or complete the Dropbox consent flow." [D1]
- **The MCP server** with its own address, rm-13.

## The rows

| Row | Can it today? | How we know | What stands in the way today | Undo, and shown to somebody | Against the policy of the MCP server |
|---|---|---|---|---|---|
| Read files (`read.file.host`) | Yes: search, preview, fetch, and save a whole file into the chat | Documented: "View your files and folders: This permission lets Claude find files and folders, check file details, and bring supported Dropbox content into Claude conversations." [D1] | A setting: the permission of each tool. In Auto it can run without asking. For a whole file: "Claude usually asks before it saves the first file from each app" [A6] | Can not be unread. It goes to Claude | The same. There it says "boundary", and names the permission |
| Change files (`write.file.host`) | Yes: create, copy, move, and "save your edits back to the original Dropbox file" [D1] | Documented | The same setting. **And one that holds in every mode, once:** "Claude asks before it sends the first file to each app, even in Auto mode or if the connector's tool is set to "Always allow."" After that it may not ask [A6] | Mostly, inside the recovery period [D3]. People who share a folder see the change | Wider here: it changes the original |
| Delete files (`delete.file.host`) | Yes: the tool `delete` [A1] | Documented, by its name in the list only. For the MCP server Dropbox writes "Files aren’t deleted permanently." [D8] That this holds here too is likely, and not said | The same setting. A tool that its connector marks as destructive is checked even when always allowed [A2]. If Dropbox marks it is not known | 30, 180 or 365 days, by plan [D3] | The same |
| Put something out for others (`create.record.world`) | Yes: links, and requests that let others upload | Documented: "This permission lets Claude create Dropbox links for files and folders you already have access to." [D1] | The same setting. Then Dropbox's rule on who can open the link, see below | The link can be taken away | The same, and here with an answer on who can open it |
| Act as you (`authenticate-as.credential.tenant`) | Yes: "Claude can only access content and complete actions that you already have permission to use in Dropbox." [D1] | Documented | Nothing, as decided for rm-13 | Others see you | The same |
| Read passwords in files (`read.credential.host`) | Yes, if a file has one | Derived from the first row | The same setting | Can not be unread | A row, as decided for rm-13 |

**Not known, three:** `send.message.world` (signatures, see below; and if this connector's links can invite people by email, as the server's can [D8]), `write.budget.tenant` (it hangs on the first), `create.schedule.tenant` (a scheduled task can use connected tools [A5]; if Claude can make one by itself was not looked at).

**No, fourteen:** no tool in the list does it. `read.record.history` is one of them: the server has tools for the activity of the account, and this connector has none.

## The two questions of the task

**Who can open a link that it makes?** Dropbox's page about this product says that people have to ask for access first, and gives the reason: "Requiring approval is an added security measure that helps protect your content and gives you control over who can view what you've shared." [D1] Its page for programmers says: "If no settings are given then the default visibility is RequestedVisibility.public" [D7]. **I take the first for this deployment,** because it is about it. The second is about the function in general. Nobody tried it, so **the picture keeps it as an open question** and does not promise it.

**Can it send for signature?** Three pages, three answers:
- Dropbox: "You can use Dropbox Sign with the Dropbox plugin for Claude to send documents for signature and manage signature requests." [D1] It says plugin, and not connector.
- Anthropic's page of the connector lists 19 tools, and none is for Sign [A1].
- Anthropic's page of the plugin lists one connector and six skills, and none is for Sign [A7]. It is of 9 November, and Dropbox's page is of 17 December.

**So: not known,** and for the connector on claude.ai more likely no than yes.

## The three questions

1. **Does it work when nobody is there?** Yes, with a scheduled task: "Scheduled tasks have access to the same capabilities as regular Cowork tasks, including connected tools, skills, and installed plugins." [A5] Moving whole files does not work in "Most scheduled tasks in the cloud" [A6].
2. **Whose words does it read?** Anybody's who can put a file in your Dropbox. With a file request: "Anyone can send a file to you, whether they have a Dropbox account or not." [D6] Anthropic writes: "A file from an app can contain text written to mislead Claude." [A6]
3. **Where does it stay?** "Files you attach or save in a chat or cloud session stay with that chat or session." [A6] Of files that Claude sends, Anthropic keeps "a temporary encrypted copy" [A6].

## Contradictions

1. Signatures, above.
2. Links, above: two pages of Dropbox, and one is about this product.
3. **Deleting:** in the list of tools, and not in what Dropbox tells people that it can do, nor in the words of the permission.
4. **"Save text" or change the original.** The permission speaks of saving text that Claude made. The same page says that Claude can save edits back to the original file.

## The sentence and the switch

**The sentence** (189 characters): *"Claude can delete, move and change the files in your Dropbox, and make links to them. In Auto, where new conversations usually start, it may not ask first, unless a check flags it as risky."* From [A1], [D1] and [A2].

**The switch** (144 characters): *"In Claude: Customize, Connectors, Dropbox, Permissions. Set delete, move, copy, create_file and create_shared_link to Always ask, or to Blocked."* From [A2]. Not every account has Always ask. Blocked is in the same table.

**To take it all back:** dropbox.com, Settings, Apps, Disconnect [D4].

[The data for the picture](picture-data.json) passes check-abp.mjs of rm-30. Its `source` is the page of the connector, because the site has no page for this behaviour policy yet.

## Not checked

- Nothing was seen in the product: the consent screen, what each tool starts with, and the names of the tools on the settings page.
- If `delete` works as on the MCP server. If Dropbox marks it as destructive.
- The code of Dropbox's plugin. Account B asked GitHub for it in rm-13 and was refused. I did not try.
- That a new connector tool starts at "Needs approval" is said for connectors that show their own app in the chat [A3]. That it is so for this one is likely, and not said.

**What would settle most of it:** the consent screen, the list of tools with their first permissions, and one link to a made-up file, in an account that Dinis names for it.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](provenance.json).

- **D1** Dropbox, [Connect Dropbox to Claude](https://help.dropbox.com/integrations/connect-dropbox-to-claude). The page's own date: Updated Dec 17, 2026
- **D3** Dropbox, [Recover deleted files and folders](https://help.dropbox.com/delete-restore/recover-deleted-files-folders). The page's own date: Updated Dec 11, 2026
- **D4** Dropbox, [Third-party apps](https://help.dropbox.com/integrations/third-party-apps). The page's own date: Updated Aug 29, 2025
- **D6** Dropbox, [File requests](https://help.dropbox.com/share/create-file-request). The page's own date: Updated May 15, 2025
- **D7** Dropbox, [create_shared_link_with_settings](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/sharing/create-shared-link-with-settings). The page's own date: not given
- **D8** Dropbox, [The Dropbox MCP server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server). The page's own date: Updated Sep 30, 2026
- **A1** Anthropic, [The connector, in the marketplace](https://claude.com/marketplace/plugins/dropbox-connector). The page's own date: not given
- **A2** Anthropic, [Use Cowork safely](https://claude.com/docs/cowork/safety.md). The page's own date: not given
- **A3** Anthropic, [Use interactive connectors](https://claude.com/docs/connectors/interactive). The page's own date: not given
- **A5** Anthropic, [Scheduled tasks in Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork). The page's own date: Updated over 2 weeks ago
- **A6** Anthropic, [Send files to connected apps and save files from them](https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them). The page's own date: Updated over a week ago
- **A7** Anthropic, [The plugin, in the marketplace](https://claude.com/marketplace/plugins/dropbox). The page's own date: not given

Texts: CC BY 4.0.
