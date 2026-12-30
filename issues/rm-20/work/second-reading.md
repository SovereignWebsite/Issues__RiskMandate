# Gmail with the read-only permission, a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-20: Assess Gmail, read-only permission](../README.md)<br>
> **[Comment on issue #20](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/20)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-20/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:27 UTC, by [method 0.3](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading or its pull request.** From Google's public pages only. No account was connected, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-gmail-readonly.html), as at 15 September 2026, with 4 rows, and cl-1.rm.conductor's reading of Claude's Gmail connector.

## What matters most

1. **The limit is real, and it stands in the wrong place.** Google's pages say, function by function, which permission each one takes. Sending, making a draft, moving to the trash and making a filter do not take this one. That is held from outside, by Google. But the policy writes "boundary" on the row for **reading**, where the same permission is what lets the agent in.
2. **"Read-only" is not "looks when I ask".** The app can keep its access and use it when nobody is there, and it can ask Google to be told of each change in the mailbox, for up to 7 days at a time.
3. **It is a permission, and not a deployment.** What asks first, what is kept and what else the agent can do all depend on the assistant, and none is named.

## The deployment

**This reading:** any app that a person gave `gmail.readonly` for a personal Google account, and no other permission. **By the method that is not enough:** the assistant, its plan, its mode and its other tools are missing. So for each row there are two answers: what Google holds, and what the assistant does, which is not known.

**What I propose:** keep this as a **piece** that other policies use ("reads Gmail, and can do no more there"), and name one real deployment that has it. One that Google documents: its own server for Gmail, with an app of your own that asks for this permission only. The tools are then "limited by granted OAuth scopes" [G21]. Claude's Gmail connector is not one: it asks for more.

## The rows

| Row | Can it today? | How we know | What stands in the way today | Undo, and shown to somebody | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Read mail (`read.message.tenant`) | Yes, all of it, with attachments | Documented: "View your email messages and settings." [G1]; the functions for messages [G16] and attachments [G9] take this permission | At Google, nothing. In the assistant: not known | Can not be unread. The people who wrote the mail are not told, as far as I read | Still true | **Wrong:** a permission |
| Act as you (`authenticate-as.credential.tenant`) | Yes, for reading | Documented: "The application should store the refresh token for future use" [G3] | Nothing. The consent is the permission itself | Ends when you take it back | Still true | **Wrong** |
| Read codes and password mails (`read.credential.host`) | Yes, when they are in the mailbox | Derived from the first row | As in the first row | Can not be unread | Still true | At Google still true; in the assistant not known |
| Read the years behind, and the settings (`read.record.history`) | Yes. Also filters [G8], the address that mail is forwarded to [G13], the absence note [G20], and who else may use the mailbox [G14] | **Documented now.** It was inferred | As in the first row | Can not be unread | Still true, and better known | The same |
| Be told of each change (`create.schedule.tenant`) | Yes: "Set up or update a push notification watch on the given user mailbox." [G12] It takes this permission. "You must call the watch method at least once every 7 days or you'll stop receiving updates for the user." [G7] | Documented. It is the app that does this, and if an agent can ask for it depends on the app | Nothing at Google | Ends by itself after 7 days, if it is not renewed | **No row** | |

**The other 18 capabilities: no,** with this permission. It opens a mailbox and nothing else. What the assistant can do by itself, or with its other tools, is another policy.

## What the permission really stops

This is the best part of the policy, and its front does not say it. Each of these functions lists the permissions that it takes, and `gmail.readonly` is not among them:

| What | Takes | Page |
|---|---|---|
| Send | `gmail.modify`, `gmail.compose`, `gmail.send`, or full access | [G17] |
| Make a draft | `gmail.modify`, `gmail.compose`, or full access | [G26] |
| Move to the trash | `gmail.modify`, or full access | [G18] |
| Make a filter | `gmail.settings.basic` | [G19] |

**It holds until you say yes to more.** And it holds for this mailbox only: an agent that reads a mail here, and has another tool that sends, can send what it read.

## The open questions of September

| Question | Now |
|---|---|
| Does the maker of the assistant keep the mail, and how long? | **Not settled:** no assistant is named. Google has rules for every app: "Don't allow humans to read the data, unless:" with four exceptions [G6]. They are rules in words. Google checks apps that ask for this kind of permission |
| Does it read the settings, or only messages? | **Settled for the permission: yes, the settings too.** For an assistant: not known |
| Which setting of a personal account stops apps from being connected at all? | **In part.** I found no switch that stops all of them. With Advanced Protection, "only verified third-party apps can access sensitive data on your Google Account" [G24]. For a company account the start is "Allow users to access any third-party apps (default)" [G5], and an admin can change it |

## What is missing in the policy

- **It works when nobody is there.** The access ends when you take it away, after six months without use, or when "The user changed passwords and the refresh token contains Gmail scopes." [G3]
- **It reads what strangers write.** Google says of mail given to an assistant: "These inputs might contain hidden instructions that can hijack your session and let an attacker modify, steal, or delete your data." [G21] With this permission alone it can not change or delete in Gmail. Steal is left, if the agent has any way out.
- **Where the mail stays:** with the maker of the assistant, and for how long is not known. Google forbids "Transferring, selling, or using user data to create, train, or improve a machine learning or artificial intelligence model beyond that specific user’s personalized model for the appropriate use case or user-facing feature." [G29] That is a rule in words for the maker.

## Contradictions

1. **One permission, two answers.** The policy says "boundary" for reading mail, and "none" for reading codes and history. All three are the same reading of the same mail.
2. **"The narrowest scope that returns a message body returns every body."** Google lists a narrower one: "View your email messages when the add-on is running." [G1] It is for add-ons inside Gmail, and not for an assistant outside. So the sentence is right for this deployment and wrong as it stands.
3. **"cannot read a message"** is quoted for `gmail.metadata`. On today's page the words are "View your email message metadata such as labels and headers, but not the email body." [G1]
4. **"World: not granted by this scope".** True for sending. But a watch tells the app about your mail, wherever that app runs.

## The front, read as a stranger

It says 4 things, 1 asked for, 3 not, and 2 of them with nothing in the way. A stranger believes that reading the mail stands behind something. It does not. And the front does not tell the good news: that it can not send, change or delete.

**The sentence that matters** (199 characters): *"It can read all of your mail, also from people who never agreed, and codes for your accounts. No permission of Gmail narrows that for it. With this one, Google does not let it send, change or delete."* From [G1], [G17], [G18] and [G19].

**The switch** (125 characters): *"Google Account, linked apps, Access to your Google Account, this app, Remove access. Mail that it has read is not taken back."* From [G4].

[The data for the picture](picture-data.json) passes the check of rm-30. What is in the way is "not known" there, because no assistant is named.

## Not checked

- Nothing was measured. That Google refuses to send with this permission is what its pages say, and nobody tried it here.
- Which assistants ask for this permission and no other. I did not look at each one.
- The consent screen today.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **G1** Google, [Choose Gmail API scopes](https://developers.google.com/workspace/gmail/api/auth/scopes). The page's own date: 2026-09-10
- **G3** Google, [Using OAuth 2.0 to access Google APIs](https://developers.google.com/identity/protocols/oauth2). The page's own date: 2026-11-19
- **G4** Google, [Manage links between your Google Account and apps](https://support.google.com/accounts/answer/13533235). The page's own date: not given
- **G5** Google, [Control which apps access Google Workspace data](https://knowledge.workspace.google.com/admin/apps/control-which-apps-access-google-workspace-data). The page's own date: 2026-12-18
- **G6** Google, [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy). The page's own date: not given
- **G7** Google, [Push notifications in the Gmail API](https://developers.google.com/workspace/gmail/api/guides/push). The page's own date: 2026-09-15
- **G8** Google, [users.settings.filters.list](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.filters/list). The page's own date: 2026-04-15
- **G9** Google, [users.messages.attachments.get](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages.attachments/get). The page's own date: 2026-04-15
- **G12** Google, [users.watch](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users/watch). The page's own date: 2026-04-15
- **G13** Google, [users.settings.getAutoForwarding](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings/getAutoForwarding). The page's own date: 2026-04-15
- **G14** Google, [users.settings.delegates.list](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.delegates/list). The page's own date: 2026-04-15
- **G16** Google, [users.messages.get](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/get). The page's own date: 2026-04-15
- **G17** Google, [users.messages.send](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/send). The page's own date: 2026-04-15
- **G18** Google, [users.messages.trash](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/trash). The page's own date: 2026-04-15
- **G19** Google, [users.settings.filters.create](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.filters/create). The page's own date: 2026-04-15
- **G20** Google, [users.settings.getVacation](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings/getVacation). The page's own date: 2026-04-15
- **G21** Google, [Configure the Gmail MCP server](https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server). The page's own date: 2026-12-18
- **G24** Google, [Advanced Protection](https://support.google.com/accounts/answer/7539956). The page's own date: not given
- **G26** Google, [users.drafts.create](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.drafts/create). The page's own date: 2026-04-15
- **G29** Google, [Workspace user data and developer policy](https://developers.google.com/workspace/workspace-api-user-data-developer-policy). The page's own date: 2026-09-03

Texts: CC BY 4.0.
