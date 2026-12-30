# Dropbox in Claude's directory: a second reading (rm-53)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-53: Assess the Dropbox connector in Claude's directory](../README.md)<br>
> **[Comment on issue #53](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/53)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-53/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026, by the method v0.3. **Written before I opened the first reading or its pull request.** From the makers' pages only. No account was connected, and nothing was tried.

**What I had read before:** everything of rm-13, also the second reading there, whose writer took the first reading here. So the two readings of this task are not strangers to each other.

## What matters most

1. **It can give away, and it cannot take back.** Its list has a tool that makes a link and one that opens a request for files. It has none that removes a link or closes a request. You do that in Dropbox.
2. **Signatures: the contradiction of rm-13 is mostly solved.** Dropbox has two things for Claude, a **connector** and a **plugin**. Its page gives signatures to the plugin [D1]. The 19 tools of the connector have none [A1].
3. **Who can open a link: still open.** See the contradictions.
4. **In Auto, nobody has to say yes to a delete.** An automatic check looks at it.
5. **In a company you may never see the consent screen.** With auto-connect, members "don’t need to log in to Dropbox or complete the Dropbox consent flow" [D1].

## The deployment

**This reading:** the connector from Claude's directory, `https://mcp.dropbox.com/claude_app_mcp`, listed in June 2026 [A1]. In Claude on the web, on a person's own plan (Pro, Max or Ultra), in Auto, with each tool as it comes.

**What it is not, and each needs its own:**

| Other deployment | What is different |
|---|---|
| **The Dropbox plugin** | Signatures: send, remind, cancel, download [D1]. If it uses the same address is not known |
| **Dropbox's own server**, `mcp.dropbox.com/mcp` | rm-13. Also restores folders and reads the activity |
| **Manual** | Each tool at "Needs approval" asks first [A2] |
| **A company** | An owner has to add it. An owner can block each tool for all, and "individual users can't override it" [A3]. File transfers are off until an owner turns them on [A3] |
| **A company with auto-connect** | Connected without a consent screen, if the email addresses match [D1] |

## The rows

There is no policy of ours for this connector, so there is nothing to compare a row with. **"The setting"** is the permission of each tool in Claude. In Auto, a tool at "Needs approval" "Runs without asking you, unless an automated check flags the action as risky." [A2] Which permission each tool has at first is not known.

| Row | What it can do | How we know | What stands in the way | Undo, and shown to somebody |
|---|---|---|---|---|
| `read.file.host` | **Yes.** Find, look at, and bring into the chat what you can open: "Claude only works with files you already have access to" | Documented [A1, D1] | The setting | No. The text goes to Claude |
| `write.file.host` | **Yes.** New files and folders, copy, move. With file transfers on: "Save edits from Claude back to the original Dropbox file" | Documented [D1] | The setting. For the original file also the switch for uploads | Not from here: the list has no tool to restore. In Dropbox, inside the recovery time |
| `delete.file.host` | **Yes**, a tool `delete` | The name, documented [A1]. That it goes to "Deleted files" is said of the other server [D2]. For this one: **derived** | The setting. If the connector marks the tool as destructive, it is checked also at "Always allow" [A2]. If it does is not known | 30, 180 or 365 days, by plan [D3] |
| `create.record.world` | **Yes.** A link for a file or folder, and a request where others put files | Documented [A1, D1] | The setting. Who can open the link: not known | **The link stays until you remove it in Dropbox.** What was seen cannot be unseen |
| `authenticate-as.credential.tenant` | **Yes.** It works with your account | Documented: "content and complete actions that you already have permission to use" [D1] | Nothing. The sign-in is the permission itself | Others see your name |
| `read.credential.host` | **Yes**, if a password lies in a file | Derived from the first row | The setting | No |

**Not known:**

- `send.message.world`. The other server's tool for links can "invite up to 25 viewers by email at the same time" [D2]. If the connector's tool can too, no page says.
- `create.schedule.tenant`. Claude's scheduled tasks can use "any connectors" that you set up [A4], so **it can work when nobody is there**. If it can make such a task by itself was not looked at.

**No tool in the list for the rest:** programs, keys, browser, code, its own permissions, money, the history of the account.

## The three questions

1. **When nobody is there?** Yes, in a scheduled task. A tool at "Always ask" then waits, or the task ends without it [A4].
2. **Whose words does it read?** Anybody's. With a file request, "Anyone can send a file to you, whether they have a Dropbox account or not." [D4] The connector can open such a request, and it can read what arrives. A text in such a file may try to give orders: this is reasoned.
3. **Where does it stay?** In the chat. The list has a tool for a download link. On the other server such a link is "temporary, single-use" [D2]. Here: not known.

## Contradictions

1. **Who can open a link?** For Claude, Dropbox writes: "Recipients must request access before they can view the content." [D1] Its page for programmers writes: "If no settings are given then the default visibility is RequestedVisibility.public" [D5]. Both can be right, if the connector gives a setting of its own. No page says so. **Until somebody tries it: open the link in a private window before you send it.**
2. **Where does the plugin work?** The page introduces it as "The Dropbox plugin for Claude Cowork and Claude Code". Further down it explains how to install it "In Claude.ai" [D1].
3. **What is it called?** Anthropic's page for the connector has the title "Dropbox plugin" [A1]. Dropbox calls something else the plugin. **A person who reads both pages can believe that they have signatures when they do not, or the other way round.**

## The sentence and the switch

> It can read, change, move and delete the files you can open in Dropbox, and make links to them. In Auto it may not ask first. It has no tool to take a link back.

> In Claude: Connectors, Dropbox, Permissions. Set delete, move and create_shared_link to Always ask, or to Blocked. Remove links in Dropbox.

**To stop:** disconnect it in Claude, and in Dropbox too, under the connected apps [D6]. Does Claude's "Disconnect" end the permission at Dropbox? Not known. A Dropbox team that blocks it later does not reach those who have it: "Blocking apps doesn’t disconnect team members who are already connected to an app." [D7]

## Since September

- Dropbox's page about Claude says "Updated Dec 17, 2026" [D1]. What changed that day it does not say.
- The connector was listed in June, before our policy of the other server was written.

## What I could not check

- The consent screen, and which permission each tool has on the first day.
- What a link looks like, and who can open it.
- What each tool can take: Anthropic's page gives the 19 names and no words about them.
- If file transfers are on for a person's own plan at the start. The page speaks only of Team and Enterprise.

## Sources

All read on 30 December 2026, at 12:35 UTC. The SHA-256 of each is in `second-reading.provenance.json`.

- [D1] [Connect Dropbox to Claude](https://help.dropbox.com/integrations/connect-dropbox-to-claude), updated 17 December 2026
- [D2] [Dropbox's own server](https://help.dropbox.com/integrations/connect-dropbox-mcp-server), updated 30 September 2026
- [D3] [Recover deleted files](https://help.dropbox.com/delete-restore/recover-deleted-files-folders)
- [D4] [File requests](https://help.dropbox.com/share/create-file-request)
- [D5] [Create a shared link, for programmers](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/sharing/create-shared-link-with-settings)
- [D6] [Third-party apps](https://help.dropbox.com/integrations/third-party-apps)
- [D7] [Apps of a team](https://help.dropbox.com/integrations/app-integrations)
- [A1] [Dropbox in Claude's marketplace](https://claude.com/marketplace/plugins/dropbox-connector)
- [A2] [Get started with Cowork, the modes](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)
- [A3] [Use connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
- [A4] [Scheduled tasks](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)
