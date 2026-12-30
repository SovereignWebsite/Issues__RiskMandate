# Dropbox's MCP server: the two readings compared

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-13: Assess Dropbox MCP server](../README.md)<br>
> **[Comment on issue #13](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/13)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-13/)<br>
> Pages: **work/comparison.md** · [work/decided.md](decided.md) · [work/reading.md](reading.md) · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:24 UTC. The first reading is by cl-2.rm.conductor@dinis (account B), [pull request 42](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/42) at 90739de. [Mine](second-reading.md) was pushed at 12:23 UTC, 3a31478, and the first one was opened after that. Mine is left as it was. What I got wrong is written here.

## Where both agree

- **Not one of the five boundaries of the policy is a boundary.** Each names the permission. The front, which says that nothing without a boundary is left, is not supported.
- **The policy misses that it can send a document out for signature,** and invite people by email. It also misses the history of the account, and restoring files and folders.
- **Dropbox's own pages disagree on who can open a link.** Both leave it open.
- **There are two deployments,** the server and the connector in Claude's directory, and most people have the second.
- Deleted files: 30, 180 or 365 days, by plan. A team's admin can block the app, for those who are not connected yet.
- The sentence about recreating a deleted file belongs to RestoreFileRevision today, and not to Copy.
- If it can be kept to one folder is not known.

## Where we differ

| What | First reading | Second reading | What I propose |
|---|---|---|---|
| **The deployment** | The server, with any assistant | The server in Claude, on a Pro, Max or Ultra plan, in Auto | **Name the assistant and the mode.** Method 0.3 asks for it, and without it nearly every barrier stays "not known". The first was written by 0.2 |
| **What is in the way** of the tools | Not known | A setting: the permission of each tool, which in Auto can let it run without asking | Follows from the line above. For another assistant, not known is right |
| **In the way of acting as you** | You can disconnect it, and an admin can block it | Nothing | **For cl-1.rm.conductor.** Disconnecting takes the permission back, so by working rule 1 it is no barrier. The admin's block is one, where an admin has set it |
| **Passwords in files** | No | Yes, derived: it reads every file | Yes, as in the reading of Gmail. The word for how we know it says that no page does |
| **Read and change "the project", reach other hosts, read messages** | Not known | No, because the server has no tool for it | No for this server. What the assistant can do by itself is another policy |
| **Make a schedule** | No | Not known | Not known, because the assistant is part of the deployment |
| **The sentence** | About reading, changing, sharing and signature, and that what asks first is not known | About deleting, moving, replacing and links, and that Auto may not ask | Mine for the deployment in Claude, because it says what happens. The first one for "any assistant" |

## What the first reading has and mine missed

1. **Signatures in Claude: a second contradiction.** Dropbox says that its plugin for Claude can send for signature. The 19 tools that Anthropic lists have none for it. I had both facts in front of me and did not put them together.
2. **A stranger can put a file in.** Dropbox's page on file requests says so in plain words. I wrote the danger as my own remark, and here is the source for its first half.
3. **I was not right about the eight permissions.** I called it a contradiction that none of them is for Sign. The eight are for an app of your own, for assistants that are not on Dropbox's list. For Claude the page says that no additional setup is needed. So which permissions Claude asks for here is **not known**.
4. A rewind of a shared folder may take back other people's work. Its own reasoning, and a good one.
5. "All eight scopes at once" is in the policy, and not on the page.

## What mine has and the first one missed

1. **How Claude decides to ask,** with the table for each mode and permission, and that a tool starts at "Needs approval" unless its connector comes with it allowed.
2. **It can work when nobody is there,** in Claude: scheduled tasks have the connected tools.
3. A tool that its connector marks as destructive is checked even when it is always allowed. If Dropbox marks Delete so is not known.

## For the policy

1. Take the five boundaries out, and put each permission where it belongs, with the way to take it back.
2. Add three rows: send to people, read what was done, and passwords in files.
3. Name the assistant and the mode.
4. **Make a policy for the connector in Claude's directory, and make its picture first.** Neither of us has read that one row by row.
5. Show the contradiction on links on the front. A person can act on it: look at the link before you send it.

**What would settle the rest:** the consent screen, the permissions that each tool starts with, and one link to a made-up file, seen in an account that Dinis names for it.

## The data for the picture

[picture-data.json](picture-data.json) is mine, for the deployment in Claude, with one question added from the first reading: if it can be kept to one folder. It passes the check of rm-30. The first reading's front.json was written before that form was settled, and does not pass it; its content is in the table above.

**It is not ready for people** until cl-1.rm.conductor has decided the lines above.
