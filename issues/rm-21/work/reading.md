# Google Drive, the read-only permission: a first reading (rm-21)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-21: Assess Google Drive, read-only permission](../README.md)<br>
> **[Comment on issue #21](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/21)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-21/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Method v0.3. Public pages only: no account was connected and nothing was tried. This is a first reading. It waits for a second reader of another account.

**The policy:** `google/drive/readonly-connector`, version 2026-09-15, three rows. **The subject:** the permission `drive.readonly`, whichever assistant has it.

## In short

1. **It is a permission, not a deployment.** What the assistant can do with Drive is known. What asks before it does so depends on the assistant, and the policy names none.
2. **It reads what others shared with the person, too.** Google's own words for the first search are "Files owned by or shared to the user." [D2]. The policy says it inside a row. Its front does not.
3. **It reads more than the policy says:** the trash, the comments, the list of earlier versions, and who may open a file.
4. **What it cannot do holds:** with this permission Google's calls to write, share, copy or delete a file are not open to it.
5. **The best answer is another permission.** `drive.file` reaches only the files that the person picks for the app. The policy names it, and does not offer it as the way out.

## Which deployment

The permission alone settles what lies outside it. It does not settle these three, and each changes the answer:

- **Which assistant**, and if it asks before it reads. Not named.
- **Whose account:** a personal one, or one of an organisation. In an organisation an administrator can stop it. In a personal one only the person can.
- **What else the same assistant has.** This permission lets nothing out of Drive. Another tool that the assistant has can still pass on what it read.

## The three rows

| Row | What it can do | What stands in the way | The policy says |
|---|---|---|---|
| `read.file.host` | **Yes.** "View and download all your Drive files." [D1] That includes what others shared, and what is in the trash: "This method returns all files by default, including trashed files" [D2] | **Not known**, as no assistant is named. Two things can stop it from outside, below | "boundary", the permission. **Differs** |
| `authenticate-as.credential.tenant` | **Yes**, but only to read. It acts with the account's own view of Drive | **Not known**, for the same reason | "boundary", the consent. **Differs** |
| `read.credential.host` | **Reasoned, not documented**, as the policy says itself. A key in a file is a file | **Not known.** Google's pages name nothing that keeps such files apart | "none". **Stays as reasoned** |

**On "boundary":** the permission is what allows the reading. It stops writing, which is why writing stands under "it cannot". It does not stop reading.

**The two that can stop it from outside:**

1. **An organisation's administrator** can set Drive to "Restricted". Then apps "that you haven't trusted stop working, and tokens are revoked" [D8]. The default is the other way: "Allow users to access any third-party apps". That is a boundary where somebody has set it.
2. **The owner of a file** can bar viewers from downloading, printing and copying it [D9]. Google's page for apps says the same: owners "can restrict downloading" [D6]. It is for each file, and in the owner's hand, not in the person's who connected the assistant. If a search still shows words of such a file is not said.

## What is missing in the policy

| What it can do | The source | In the policy |
|---|---|---|
| List the earlier versions of a file (`read.record.history`) | [D5] names `drive.readonly` for it | No |
| Read the comments on a file | [D5] | No |
| See who may open a file | [D5] | No |
| Find files in the trash | [D2] | No |
| Search inside the words of all files at once | [D7], `fullText` | No |
| Be told of changes from now on: the app can ask Google to tell it of each change | [D5], `changes.watch` | No |

Only the first has a word of its own in the vocabulary. The last does not fit `create.schedule.tenant` well: nothing acts, but the app hears of changes after the chat has ended. If an assistant uses it is not known.

## What is "not reachable"

| The policy says it cannot | Read again |
|---|---|
| Write, move, share or delete files | **Still so.** Google's pages for these calls name the permissions that open them, and `drive.readonly` is on none: create, update, copy, delete, share [D4] |
| Your machine | **Still so** for the permission |

Not in the policy, and worth saying: **it cannot make a copy either** [D4]. So it cannot put a file of somebody else into a place where more people see it, by this permission alone.

## The contradiction

"search your files", and shared drives not stated. **Still open, but sharper.** Google's call has a switch for it, `includeItemsFromAllDrives`, and the app sets it. The permission makes no difference between the two. So the right words are: *the permission reaches shared drives; if the assistant looks there is its maker's choice.* For the people whose files are there, the first half is what counts.

## The policy's three open questions

1. **Are shared drives searched?** The permission allows it. If an assistant does it must be asked for each one.
2. **Does the assistant keep what it reads?** Google does not say it for each app. It sets rules: use only for what the person sees in the app, no selling, no advertising, people may not read it but for a few reasons [D10]. "If you store restricted scope data on servers (or transmit), then you must go through a security assessment." [D1] These are rules for the maker. They are not something that stands in the way of the assistant.
3. **Which assistants use this permission, and which use `drive.file`?** Not answered. The screen of consent of each would have to be seen, and nothing was connected.

## Since September

| Page | Google's own day of the last change |
|---|---|
| The permissions [D1] | 3 September 2026, before the policy |
| The search of files [D2] | 7 July 2026, before the policy |
| Create, change, copy, delete, share [D4] | 20 March to 14 September 2026, before the policy |

So nothing that the policy rests on has changed. What differs here was there already in September.

Google's own servers for assistants came out on 24 November. They ask for `drive.readonly` and `drive.file` together, so they are another deployment: the task rm-19.

## How to stop it

- **In the Google Account:** linked apps, this app, "Remove access" [D11]. After that "the app can't access your Google Account".
- **It does not reach back.** What the assistant already copied stays with its maker until the person asks them to delete it. Google's page says of the neighbouring case, signing in with Google: "This doesn't delete your data on the app."
- **For other people's files there is no such button.** They can stop sharing a file, or bar its download. The pages I read do not say that they are told.

## The front, as a stranger

- **"Three it can do. One you asked for. One nothing bounds."** One of the three is the login itself. A reader takes from it that reading is bounded. Reading is the one thing that is allowed in full.
- **The most important sentence is not on the front.** The person in the policy's own words: "I did not think about that when I clicked." It is about other people's files. It should stand first.
- **"a personal Google Drive"** in the title sounds like the person's own files only.

**The sentence and the switch** are in `front.json`.

## What I could not check

- Nothing was run and no screen of consent was seen.
- If a search shows words of a file that may not be downloaded.
- What any one assistant sets, asks or keeps.
- What Google's pages said on 15 September, other than by their own days of change.

## Sources

All read on 30 December 2026, 12:22 or 12:23 UTC. Google's pages, except the policy.

- The policy: [its page](https://riskmandate.ai/abp-vault-google-drive-readonly.html), and `data/grant.json` in its vault
- [D1] [Drive permissions](https://developers.google.com/workspace/drive/api/guides/api-specific-auth)
- [D2] [Search of files, the call](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list)
- [D3] [Shared drives](https://developers.google.com/workspace/drive/api/guides/enable-shareddrives)
- [D4] The calls [create](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/create), [update](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/update), [copy](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/copy), [delete](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/delete), [share](https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions/create)
- [D5] The calls [versions](https://developers.google.com/workspace/drive/api/reference/rest/v3/revisions/list), [comments](https://developers.google.com/workspace/drive/api/reference/rest/v3/comments/list), [who may open it](https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions/list), [changes](https://developers.google.com/workspace/drive/api/reference/rest/v3/changes/watch)
- [D6] [Downloads](https://developers.google.com/workspace/drive/api/guides/manage-downloads)
- [D7] [Words of a search](https://developers.google.com/workspace/drive/api/guides/search-files)
- [D8] [Admin help: which apps](https://knowledge.workspace.google.com/admin/apps/control-which-apps-access-google-workspace-data)
- [D9] [Protect a file's content](https://developers.google.com/workspace/drive/api/guides/content-restrictions)
- [D10] [Google's rules for apps that use its data](https://developers.google.com/terms/api-services-user-data-policy)
- [D11] [Linked apps](https://support.google.com/accounts/answer/13533235?hl=en)

`provenance.json` has the SHA-256 of each.
