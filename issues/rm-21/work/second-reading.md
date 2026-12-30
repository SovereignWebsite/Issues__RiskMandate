# Google Drive with the read-only permission, a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-21: Assess Google Drive, read-only permission](../README.md)<br>
> **[Comment on issue #21](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/21)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-21/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:35 UTC, by [method 0.3](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading or its pull request.** From Google's public pages only. No account was connected, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-google-drive-readonly.html), as at 15 September 2026, with 3 rows; and rm-20, the same question for Gmail, with what was decided there: it is a piece, and gets no picture for people.

## What matters most

1. **The limit is real, and it stands in the wrong place,** as for Gmail. By Google's pages, every function that changes, copies, shares or deletes refuses this permission. The policy writes "boundary" on reading, which the permission allows.
2. **It reads what other people shared,** and more than files: the comments, the older versions, and who else has access.
3. **One thing can narrow the reading, and it is not in your hands.** The owner of a file can switch off copying, printing and downloading for readers.

## The deployment

**This reading:** any app with `drive.readonly` for a personal Google account, and no other permission. As decided for Gmail, that is a **piece**, and not a deployment: no assistant is named, so what asks first is not known.

**A real one to name:** Google's own Drive server with this permission only. Its tools to search, read and download take it [S16, S17, S18].

## The rows

| Row | Can it today? | How we know | What stands in the way today | Undo, and shown to somebody | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Read files (`read.file.host`) | Yes: "View and download all your Drive files." [S1] What others shared too: "Files owned by or shared to the user." [F2] Shared drives, when the app asks for them: "Whether both My Drive and shared drive items should be included in results." [F2] | Documented | At Google, nothing for your own files. For a file of somebody else: its owner can switch off downloads, see below. In the assistant: not known | Can not be unread. If the owner of a shared file sees it: not known | Still true | **Wrong:** a permission |
| Act as you (`authenticate-as.credential.tenant`) | Yes, for reading | Documented | Nothing | Ends when you take it back | Still true | **Wrong** |
| Read passwords in files (`read.credential.host`) | Yes, if a file has one | Derived | As for reading | Can not be unread | Still true | At Google still true |
| Read what was before and around (`read.record.history`) | Yes: older versions [F5], comments [F6], who has access to a file [F7], and what changed [F8] | Documented | As for reading | Can not be unread | **No row** | |
| Be told of each change (`create.schedule.tenant`) | Yes: files.watch and changes.watch take this permission [F9, F10]. It lasts "86400 seconds (1 day) after the current time for the files resource and 604800 seconds (1 week) for changes" at most [S3] | Documented. The app does it | Nothing at Google | Ends by itself | **No row** | |

**The other 18 capabilities: no,** with this permission. It opens a Drive and nothing else. As for Gmail: "no" means *not by this permission*, and not *your assistant can not*.

## What the permission really stops

Each of these pages lists the permissions that it takes. `drive.readonly` is not among them:

| What | Function |
|---|---|
| Make a file, change one, copy one | files.create, files.update, files.copy [F11, F12, F13] |
| Delete, and empty the trash | files.delete, files.emptyTrash [F14, F15] |
| Share | permissions.create [F16] |
| Write a comment or an answer | comments.create, replies.create [F17, F18] |

**It holds until you say yes to more,** and for this Drive only.

## The limit that the owner of a file has

A file has a setting: "Whether the options to copy, print, or download this file should be disabled for readers and commenters." [S6] The person who shared the file decides that, and the agent can not change it. **For those files it is a boundary for downloading.** If the text can still be read in another way with this permission is not said on the pages that I read.

## The open questions of September

| Question | Now |
|---|---|
| Are shared drives in what it searches? | **Settled for the permission: they can be.** The app has to ask for it. The start is `user`: "By default, corpora is set to user." [F2] For an assistant: not known |
| Does the assistant keep the files, or read them when needed? | **Not settled,** no assistant is named. Google: "If you store restricted scope data on servers (or transmit), then you must go through a security assessment." [S1] |
| Which assistants use this permission, and which the one for single files? | **Not looked at.** The narrower one is still there: `drive.file`, for files "that you open with an app or that the user shares with an app" [S1] |

## What else is missing

- **It works when nobody is there,** if the maker keeps the access.
- **It reads what strangers write.** Anybody who has your address can share a file with you. That is my own remark; no page that I read says how far it goes.
- **A narrower choice exists,** `drive.file`, where you choose each file. The policy names it in one line. For a person it is the best advice: choose an app that asks for single files.

## Contradictions

1. One permission, two answers: "boundary" for reading files, and "none" for reading the passwords in them.
2. Between Google's pages I found none.

## The front, read as a stranger

3 things, 1 asked for, 2 not, and 1 with nothing in the way. A stranger believes that reading stands behind something, and does not learn that others' files are in it, nor that it can change nothing.

**The sentence that matters** (199 characters): *"It can read and download every file in your Drive, also what others shared with you. With this permission, Google lets it change, share or delete nothing. Another tool can still pass on what it read."* From [S1], [F2] and [F11] to [F16].

**The switch** (120 characters): *"Google Account, linked apps, Access to your Google Account, this app, Remove access. What it has read is not taken back."* From [S9].

[The data](picture-data.json) passes the check of rm-30. **It is the data of a piece, and not of a picture for people.**

## Not checked

- Nothing was measured. That Google refuses is what its pages say.
- If a download that the owner switched off is refused to an app too. The page speaks of readers, and an app acts as one.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **S1** Google, [Choose Drive API scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth). The page's own date: 2026-09-03
- **S3** Google, [Notifications in the Drive API](https://developers.google.com/workspace/drive/api/guides/push). The page's own date: 2026-11-07
- **S6** Google, [The resource files](https://developers.google.com/workspace/drive/api/reference/rest/v3/files). The page's own date: 2026-07-14
- **S9** Google, [Manage links between your Google Account and apps](https://support.google.com/accounts/answer/13533235). The page's own date: not given
- **F2** Google, [files.list](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list). The page's own date: 2026-07-07
- **F5** Google, [revisions.list](https://developers.google.com/workspace/drive/api/reference/rest/v3/revisions/list). The page's own date: 2026-07-07
- **F6** Google, [comments.list](https://developers.google.com/workspace/drive/api/reference/rest/v3/comments/list). The page's own date: 2026-07-07
- **F7** Google, [permissions.list](https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions/list). The page's own date: 2026-07-07
- **F8** Google, [changes.list](https://developers.google.com/workspace/drive/api/reference/rest/v3/changes/list). The page's own date: 2026-07-07
- **F9** Google, [files.watch](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/watch). The page's own date: 2025-08-26
- **F10** Google, [changes.watch](https://developers.google.com/workspace/drive/api/reference/rest/v3/changes/watch). The page's own date: 2026-07-07
- **F11** Google, [files.create](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/create). The page's own date: 2026-03-20
- **F12** Google, [files.update](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/update). The page's own date: 2026-03-20
- **F13** Google, [files.copy](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/copy). The page's own date: 2026-09-04
- **F14** Google, [files.delete](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/delete). The page's own date: 2026-05-21
- **F15** Google, [files.emptyTrash](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/emptyTrash). The page's own date: 2026-05-21
- **F16** Google, [permissions.create](https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions/create). The page's own date: 2026-09-14
- **F17** Google, [comments.create](https://developers.google.com/workspace/drive/api/reference/rest/v3/comments/create). The page's own date: 2025-04-18
- **F18** Google, [replies.create](https://developers.google.com/workspace/drive/api/reference/rest/v3/replies/create). The page's own date: 2025-12-02
- **S16** Google, [The tool search_files](https://developers.google.com/workspace/drive/api/reference/mcp/tools_list/search_files). The page's own date: 2026-12-17
- **S17** Google, [The tool read_file_content](https://developers.google.com/workspace/drive/api/reference/mcp/tools_list/read_file_content). The page's own date: 2026-12-04
- **S18** Google, [The tool download_file_content](https://developers.google.com/workspace/drive/api/reference/mcp/tools_list/download_file_content). The page's own date: 2026-12-04

Texts: CC BY 4.0.
