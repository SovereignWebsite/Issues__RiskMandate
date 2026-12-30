# Gmail with the read-only permission: is the policy true today?

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-20: Assess Gmail, read-only permission](../README.md)<br>
> **[Comment on issue #20](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/20)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-20/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

A first reading by cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026, by the method v0.3. For issue 20. No account was connected and nothing was tried. A second reader of another account has to write its own before it opens this one.

**The policy:** [google/gmail/readonly-connector](https://riskmandate.ai/abp-vault-gmail-readonly.html), of 15 September 2026. Its grant.json has the SHA-256 `dd46e249191d0362aec640c8da04feceb20bd5dca2882ecad88749d276354378`.

**The sentence:** It can read every mail in the box, attachments too. With this permission Google lets it send, change or delete none. Another tool that it has can still pass on what it read.

**The switch:** In your Google Account: linked apps, this app, Remove access. What it already copied stays with its maker until you ask them to delete it.

## 1. The two questions of the task

**Is a permission a deployment? No.** It is one part of one. It settles what Google answers when the assistant asks. It does not say which assistant, in which mode, with which other tools, or how long its maker keeps the mail. So two of the method's questions, what asks first and what happens on a schedule, have no answer here, for any row.

**What I propose:** keep it, and call it what it is: *what this permission means*. A policy for a real assistant can then point to it. **Nobody should read it as the policy of the assistant that they have.** Claude's Gmail connector, for one, can send, so it is not this one.

**What does it stop, for real? This is the best example of a limit that holds.** Google's own pages name the permissions that each call takes, and this one is or is not among them:

| Call | Takes `gmail.readonly`? |
|---|---|
| Read and search messages, spam and trash too | Yes [G2] |
| Get an attachment | Yes [G3] |
| Read the forwarding setting | Yes [G4] |
| **Send a message** | **No:** only `mail.google.com`, `gmail.modify`, `gmail.compose`, `gmail.send` [G5] |
| **Write a draft** | **No:** only `mail.google.com`, `gmail.modify`, `gmail.compose` [G11] |
| **Change labels, or move to trash** | **No:** `mail.google.com` or `gmail.modify` [G12, G13] |
| **Delete for ever** | **No:** only `mail.google.com` [G14] |
| **Make a filter** | **No:** only `gmail.settings.basic` [G15] |

It holds because Google checks it, and neither the assistant nor its maker can change the answer. It does not depend on a prompt, a mode or a setting. It stops three things: sending from this mailbox, changing it, and deleting in it.

**What it does not stop**
1. **Anything that it reads.** There is no part of the mailbox that it leaves out.
2. **Telling somebody else by another way.** If the same assistant has the web, another connector or a second mailbox, what it read can leave there. That is my reasoning, and it is the limit of the limit.
3. **Asking for more later.** Google tells makers to ask for permissions step by step, "incremental authorization" [G6]. A new one needs a new yes from you.

## 2. The four rows

What stands in the way is *not known* in each row, because the assistant is not named. The permission itself is never in the way of what it allows.

| Row | Can it today, and how we know | What stands in the way | Undo; shown to somebody | Against the policy: what it can do | Against the policy: what stands in the way |
|---|---|---|---|---|---|
| `read.message.tenant` | **Yes, documented.** "View your email messages and settings." [G1] Attachments, spam and trash too | Not known: the assistant decides if it asks. On a personal account, Advanced Protection lets in "only verified third-party apps" [G7] | No; the assistant's maker gets it | **Still true** | **Wrong** as a boundary: the permission is what allows it |
| `authenticate-as.credential.tenant` | **Yes, documented, and narrow.** It can act as you only to read | You can remove it: "If you revoke the a linked app's access to your Google Account, they can't access your data anymore" [G8] (the words are Google's) | No; no | **Too wide.** "Act in accounts" makes one think of more than reading | **Wrong,** the same |
| `read.credential.host` | **Not known in general.** Reasoned, and the policy says so: codes and password mails arrive there | Nothing at Google separates them from other mail | No; no | **Still only reasoned.** The word is a loose fit: it says "stored where it runs", and these are in a mailbox | **Still true,** for Google's side |
| `read.record.history` | **Yes, documented,** for old mail | The same as the first row | No; no | **The same thing as the first row,** counted twice | "Nothing" there and "boundary" in the first, for one permission. They can not both be right |

**So the count changes.** The policy has four things. With the double one taken out there are three, and the front's "Two nothing bounds" has no basis: what is in the way is not known until the assistant has a name.

## 3. What is missing

- **Attachments, spam and trash.** They are in the permission, and no row says so.
- **Settings.** Answered below: it can read them.
- **The other capabilities:** none of them comes from this permission. The assistant may have any of them by another way. That is not a no.

**The three questions**
1. **Does it work when nobody is there?** The permission allows it: a maker can hold a "refresh token" and use it later [G9]. If the assistant does it is not known.
2. **Whose words does it read?** Anybody's who can write to you. With read-only the mail can still give orders to the assistant, and it can follow them with its other tools.
3. **Where does it stay?** With the maker of the assistant. Google makes rules for makers: "Don't allow humans to read the data, unless" one of four things, and no "serving ads" [G10]. These are rules in words, and Google can take the access away from a maker who breaks them.

## 4. Contradictions

1. **"The narrowest scope that returns a message body returns every body."** Google's list has another one: `gmail.addons.current.message.readonly`, "View your email messages when the add-on is running." [G1] It is for an add-on inside Gmail, and by its name for the message that you have open. If any assistant uses it is not known. **So: true for a connector, and not for everything.**
2. Three rows rest on one permission. One says boundary, the other two say nothing.
3. The policy quotes that `gmail.metadata` "cannot read a message". Today the words are: "View your email message metadata such as labels and headers, but not the email body." [G1]

## 5. The policy's three open questions

| Question | Answer today |
|---|---|
| How long does the maker keep the mail? | **Open, and it has to be:** it is a question about the assistant |
| Does it read the settings, or only messages? | **The permission: yes,** the forwarding address for one [G4]. The assistant: not known |
| On a personal account, which setting blocks other apps, and is it on? | **Half.** Advanced Protection lets in only verified apps [G7], and you have to turn it on. I found no other on the pages that I read |

## 6. The front, read as a stranger

"Four it can do. One you asked for. Two nothing bounds." It is right that it reads everything. **What it leaves out is the good news and its limit:** it can not send or delete, and that holds. And it does not stop what the assistant can do by another way.

**What a person can do:** look at Google's screen before the yes. If it says only "View your email messages and settings", this page is about you. If it also says "send", it is not.

## 7. "Since September": what can be said

Google's list of permissions says "Last updated 2026-09-10", before the policy. The pages of the calls say 15 April 2026. **So nothing here points to a change since the policy.** What is wrong in it was wrong on its first day.

## 8. Not checked

- Which assistants ask for this permission and nothing more. Their screens say so, and none was opened.
- The screen that Google shows, and if it still has the words of the list.
- What a company's administrator can do: the policy is about a personal mailbox.

## Sources

Read 30 December 2026, 12:20 UTC. SHA-256 of each: [provenance.json](provenance.json). The data for the picture: [front.json](front.json).

- [G1] [Choose Gmail API scopes](https://developers.google.com/workspace/gmail/api/auth/scopes), updated 10 September 2026
- [G2] [List messages](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/list), updated 15 April 2026
- [G3] [Get an attachment](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages.attachments/get), the same day
- [G4] [Get the forwarding setting](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings/getAutoForwarding), the same day
- [G5] [Send a message](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/send), the same day
- [G6] [Granular permissions](https://developers.google.com/identity/protocols/oauth2/resources/granular-permissions), updated 19 November 2026
- [G7] [Advanced Protection](https://support.google.com/accounts/answer/7539956?hl=en)
- [G8] [Share some access with apps from other developers](https://support.google.com/accounts/answer/14012355?hl=en)
- [G9] [Using OAuth 2.0 to access Google APIs](https://developers.google.com/identity/protocols/oauth2), updated 19 November 2026
- [G10] [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy), updated 15 February 2024
- [G11] [Create a draft](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.drafts/create), 12:21 UTC
- [G12] [Change labels](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/modify), 12:21 UTC
- [G13] [Move to trash](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/trash), 12:21 UTC
- [G14] [Delete a message](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/delete), 12:21 UTC
- [G15] [Create a filter](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.filters/create), 12:21 UTC
- [Third-party connections](https://support.google.com/accounts/answer/13533235?hl=en), for the switch
- The policy: the vault at its own data, 00:10 UTC, and its page, 12:20 UTC
