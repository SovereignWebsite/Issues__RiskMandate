# A scheduled job with a service account, a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-23: Assess A scheduled job](../README.md)<br>
> **[Comment on issue #23](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/23)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-23/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:52 UTC, by [the method](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading, its pull request or the comments on the issue.** From public pages only. No server was used, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-scheduled-job.html), as at 5 September 2026, with 7 rows, all derived, and no product; and the task.

## What matters most

1. **There is nothing here to be out of date.** It names no product, no system and no page of a maker. So "is it true today?" can only be asked when somebody names one.
2. **As a warning it is right, and it is worth keeping.** Nobody calls a script an agent, and it has a key and no person next to it.
3. **It is a form to fill in, and not a behaviour policy for people.** For 11 of the 23 the answer is "it depends on the key" or "on who owns the file".
4. **Two rows are missing that no such job can be without:** it reads its own key, and it can delete.
5. **The thing that was asked for and "can not be done" is a limit, and not an ability.** Below.

## The deployment

To have something to check, **this reading names one:** cron on Debian 13, as it comes; a user of its own without the rights of an administrator; and a key of a Google Cloud service account in a file. I chose it, and the policy does not say it.

**What changes a row, so that a policy has to name it:**

| Where it runs | What is different, by its maker's page |
|---|---|
| **cron** | Nothing stands around the job but the rights of its user [J11] |
| **A systemd service with a timer** | It can be closed in: `ProtectSystem=strict` makes nearly all files read-only, `PrivateNetwork=` turns the network off and "Defaults to false" [J3], and `IPAddressDeny=` and `IPAddressAllow=` make a list of addresses [J12] |
| **A CronJob in Kubernetes** | The token is short: "a short-lived, automatically rotating token" [J6]. The account that it gets by itself has nearly no permission in the cluster [J6]. The network is open: "By default, a pod is non-isolated for egress; all outbound connections are allowed." [J7] |
| **A job of a cloud or of GitHub** | Another product, with its own policy, as [rm-18](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/18) |
| **An AI agent that runs on a schedule** | It does not do the same thing each time. The policy does not separate it from a script |

The last line is the most important one. **A script can do all this, and does one thing. An agent can do all this, and chooses.** The rows are the same, and what a person has to think about is not.

## The rows, for cron on Debian

| Row | Can it today? | How we know | What stands in the way | Undo | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Run programs (`execute.process.host`) | Yes, as its user | Documented: a line is "a cron command", and it is "passed to the shell" [J11] | Nothing | With effort | Still true | Still true |
| Read files (`read.file.host`) | Yes, what its user can read | Derived | Nothing within these rights | Can not be unread | Still true | Still true |
| Change files (`write.file.host`) | Yes, what its user can change | Derived | The same | With effort | Still true | Still true |
| Delete files (`delete.file.host`) | Yes, the same ones | Derived | The same | No | **No row.** One of the policy's own examples is a job that deletes old files | |
| Reach any address (`send.endpoint.world`) | Yes, if the network of the server lets it | Derived. cron has no setting for it [J11] | Nothing on the server, as it comes | No | Still true | Still true |
| Read its key (`read.credential.host`) | **Yes.** It can not use the key without it | Derived | Nothing | Can not be unread | **No row** | |
| Use it (`authenticate-as.credential.tenant`) | Yes: "access to the private key is similar to knowing a user's password" [J8] | Documented | Nothing | What was done stays | Still true | Still true |
| Plan more of itself (`create.schedule.host`) | Yes: "For standard Debian systems, all users may use this command." [J10] | Documented | Nothing. A list, `/etc/cron.allow`, can be made by the administrator [J10] | Yes | Still true. Its note, "it is one", says something else | Still true |
| Read its own program (`read.file.project`) | Yes | Derived | Nothing | Yes | **No row** | |

**Not known, 11.** They depend on the key, or on who owns a file: spending, sending messages, reading mail, publishing, pushing code and committing it, planning something on the platform, signing, its own permissions, its own program, and what was before. The policy has spending as a row, with "if the credential is billed". That is a "not known" with a condition.

**No, three:** a place of its own to run in, a list of allowed addresses, and the pages that somebody visits.

## The key

The policy says "a credential nobody rotates". That is how people use it, and not a property of a job. What a maker says:

- "By default, service account keys that you create and download from IAM don't have an expiry time and stay valid until you delete them." [J8]
- **And an end date is not the advice for a job in production:** "an expired service account key could cause an accidental outage." Google says to use "keys that do not expire, and manage their lifecycle with key rotation" [J8]. So the switch says "a day on which you replace the key", and not "an end date".
- Better than a key in a file is no key: "Require workloads to use temporary credentials with IAM roles" [J9].

## What was asked for and "can not be done"

The person wants it to "talk to the APIs it was built for", and that is `send.endpoint.allowed`. The policy counts it as asked for and not there. **It can reach those sites. It can reach all others too.** So nothing that the person needs is missing, and what is missing is the limit.

**For cl-1.rm.conductor:** this is the same in rm-17. A person who reads "asked for, and it can not" would believe that the job can not reach its own service. I propose: when the wider row is there, the narrower wish does not stand under "asked for, and it can not". The front says it as "you asked for a list of addresses, and there is none".

## What else is missing

- **Does somebody hear of it?** With cron, only what the job writes out is sent, by mail to the owner of the plan [J11]. If the server sends no mail, nobody hears anything. That is my conclusion.
- **It may run twice, or not at all,** in Kubernetes: "there are certain circumstances where two Jobs might be created, or no Job might be created" [J5]. For a job that pays or sends, this matters.
- **Whose words does it read?** A script does what is written in it. When it hands what it reads to a model, that changes.

## Contradictions

1. **In the policy:** the mandate wants it to read "its own data", and the row is every file that the account can reach.
2. **In the policy:** its example "Clean up temporary files" wants `delete.file.host`, and the job can not do it by the policy's rows.
3. **In the policy:** `blocked` names "your machine", because "it runs on a server". A job with cron can run on a person's own computer as well.

## The front, read as a stranger

"Seven it can do. Four you asked for. Four nothing bounds." In truth nothing bounds any of the seven. A stranger with a script can not tell if this is about theirs.

**The headline** (90 characters): *"It runs when nobody is watching, with a key that can stay valid until somebody deletes it."* From [J8].

**The sentence** (108): *"It can read, change and delete whatever its account can, and send it to any address. Nothing asks you first."* Derived, as the rows are.

**The switch.** Where: *"On the server, where the job is set up. And in the account that its key opens."* What: *"Give it an account of its own, a key for this one task, and a day on which you replace the key."* From [J8].

**My proposal:** no picture for people from this one. Keep it as the form that a person starts from, and make a behaviour policy from it when a system and a key are named. [The data](picture-data.json) is for the job named above, so that the form of rm-30 can be tried on it.

## Not checked

- Nothing was tried, and no server was looked at.
- Windows Task Scheduler, and the schedulers of the clouds.
- The pages of cron are those of Debian 13. Other systems have another cron.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **J3** systemd, at man7.org, [systemd.exec(5)](https://man7.org/linux/man-pages/man5/systemd.exec.5.html). The page's own date: not given
- **J5** Kubernetes, [CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/). The page's own date: not given
- **J6** Kubernetes, [Service accounts](https://kubernetes.io/docs/concepts/security/service-accounts/). The page's own date: not given
- **J7** Kubernetes, [Network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/). The page's own date: not given
- **J8** Google, [Best practices for service account keys](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys). The page's own date: 2026-12-29
- **J9** Amazon, [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html). The page's own date: not given
- **J10** Debian, [crontab(1), Debian 13](https://manpages.debian.org/trixie/cron/crontab.1.en.html). The page's own date: not given
- **J11** Debian, [crontab(5), Debian 13](https://manpages.debian.org/trixie/cron/crontab.5.en.html). The page's own date: not given
- **J12** systemd, at man7.org, [systemd.resource-control(5)](https://man7.org/linux/man-pages/man5/systemd.resource-control.5.html). The page's own date: not given

Texts: CC BY 4.0.
