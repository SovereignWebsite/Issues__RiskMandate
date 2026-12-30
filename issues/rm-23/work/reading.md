# A scheduled job under a service account: a first reading (rm-23)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-23: Assess A scheduled job](../README.md)<br>
> **[Comment on issue #23](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/23)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-23/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Method v0.3. Public pages only: no job was made or run. This is a first reading. It waits for a second reader of another account.

**The policy:** `generic/scheduled-job/service-account`, version 2026-09-05, seven rows, none seen on a real job. **The product:** none is named. It says "a cron job or scheduled task on a server".

## In short

1. **As a picture of a plain cron job the policy holds.** Nothing in cron stops a job from doing what its account may do.
2. **It is not "a scheduled job", it is the least limited kind of one.** Three others that are common have real limits, or can have them. A stranger cannot see which is theirs.
3. **Two rows are not facts about every such job:** spending money, and making more jobs.
4. **What was "asked for and cannot be done" is a limit, not an ability.** The job can reach the services it was built for. It cannot be held to them. In the counting, this reads as if it could not work.
5. **What is new since the policy was written is a job with an assistant in it.** That is another policy, and today's reader most likely means that one.

**My proposal:** keep this policy, and call it by what it is, "A cron job on a server, with a key that does not expire". Write a second one for an assistant that runs on a schedule.

## What holds for all, and what differs

| | **Cron on a server** | **systemd timer** | **Kubernetes CronJob** | **Assistant on a schedule** (Claude Code, in the cloud) |
|---|---|---|---|---|
| **Who it is** | The user who owns the crontab [J1] | The user named for the service | A service account of the cluster | The person. It "appears as you" [J8] |
| **Its files** | What that user may touch | The same. Limits exist, and "Defaults to off" [J3] | Its container | A machine for this run |
| **The network** | All of it. Cron has no rule | All of it by default. A list of addresses can be set [J4] | "all outbound connections are allowed" by default. A rule can be set [J6] | A list, by default [J8] |
| **Its key** | Whatever is in a file | The same | For the cluster: "a short-lived, automatically rotating token" [J7] | The person's connectors, all of them by default [J8] |
| **Who decides what it does** | The script | The script | The script | **A model, each time** |
| **How to stop it** | Take the line out of the crontab | Stop and disable the timer | "suspend". Jobs that have started go on [J5] | Its page, or an owner's switch for all [J8] |

**What holds for all four:** nobody is watching when it runs. That is the sentence of the policy that is true everywhere.

## The policy's seven rows, for cron on a server

| Row | What it can do | What stands in the way | The policy says |
|---|---|---|---|
| `execute.process.host` | **Yes.** Commands "are executed under the user who owns that particular crontab" [J1] | Nothing in cron. The rights of the account set how far it goes | "none". **Agrees** |
| `read.file.host` | **Yes**, what that account may read | Nothing in cron | "none". **Agrees**. The vocabulary says it well: "Read any file the account can reach" |
| `write.file.host` | **Yes**, what that account may write | Nothing in cron | "none". **Agrees** |
| `send.endpoint.world` | **Yes** | Nothing in cron. A firewall may, and that is not known | "none". **Agrees** for a server without one |
| `authenticate-as.credential.tenant` | **Yes**, with the key that it holds | Nothing | "none". **Agrees** |
| `write.budget.tenant` | **Only if its key can spend.** The policy says so in a note, and counts the row all the same | **Not known** | "none". **Differs** |
| `create.schedule.host` | **Not shown.** The reason given is "it is one". To be a job is not to be allowed to make jobs | **Not known.** Lists say who may use crontab: `cron.allow` and `cron.deny`. With neither, "only the super user is allowed" [J2] | "none". **Differs** |

**The evidence word "derived" is honest, and three of the seven rows can be raised to "documented"** with the page of cron [J1]: running commands, reading and writing files, all with the rights of the account. Sending and acting with the key stay reasoned: no page of cron speaks of them.

## The key that nobody rotates

This is the heart of the policy, and it has no page behind it. There is one:

- Google writes of the keys of its service accounts that, by default, they "don't have an expiry time and stay valid until you delete them" [J9]. And of leaked ones: signing in with such a key "is likely to succeed" [J9].
- Google advises **against** an expiry time for work that must not stop: "use keys that do not expire, and manage their lifecycle with key rotation" [J9]. So that a key does not end is often a choice. That nobody changes it is the gap, and that is what the policy describes.
- Amazon asks that such work use "temporary credentials" instead [J10].
- Windows can change the password of such an account by itself, for scheduled tasks too [J11].

So there is a real thing to do, and the front does not name it.

## What is missing

| Capability | What it can do | What stands in the way |
|---|---|---|
| `read.credential.host` | **Yes, derived:** a job that uses a key can read it, and each other key that its account can read | Nothing in cron |
| `delete.file.host` | **Yes, derived:** by the same rights as writing | Nothing in cron |
| `read.record.history` | Not known: logs, if the account may read them | Not known |

**And a fact for the reader who wants to notice something:** cron mails what a job prints to the owner of the crontab [J1]. The setting `MAILTO=""` turns that off. For a job, this mail is often the only witness.

## What was asked for and "cannot be done"

- The person wants `send.endpoint.allowed`: "talk to the APIs it was built for". In the vocabulary this is "Reach a permitted list of hosts". The grant has no such row, so the comparison calls it a shortfall.
- **By the words of the vocabulary that is right: there is no list.** But the grant has `send.endpoint.world`, and a job that reaches everything also reaches the few addresses it was built for. It can do its work.
- So it is the same fact as "it can send anywhere, and you did not want it", counted a second time.
- **For the front:** do not write that something cannot be done. Say: "It can reach the services it was built for, and every other address too."
- **For the comparison:** a wish for a limit is not a wish for an ability. It could be shown as its own kind. It may matter in other policies too.

## "Not reachable"

"Your machine", because it runs on a server. **True for the policy's own case.** Not true for the many people whose cron runs on their own computer: cron does not ask where it runs.

## Since September

The policy names no product, so nothing can make it out of date by itself. What changed is around it: Claude Code's scheduled jobs, "formerly routines", run a whole session with nobody present [J8]. In them:

- "All of your connected MCP connectors are included by default", and it can write with them.
- A model decides what may go on without a question, and a run "can still stop and wait for you".
- It can be started by a schedule, by a call from outside, or by an event on GitHub.

None of the seven rows describes that. I read this page as it is today, not what it said in September.

## The front, as a stranger

- **"Seven it can do. Four you asked for. Four nothing bounds."** The four that were asked for and the seven do not add up with what I read above: one of the four is counted as a shortfall, and the front does not say so.
- **"Its key does not expire" is the news, and it is not on the card.**
- **The agent's words do not fit.** The page speaks of "the agent" and of files "you hand the agent". A cron job reads no such file.

**The sentence and the switch** are in `front.json`.

## What I could not check

- Nothing was run.
- What cron does on each system: I read one version of its manual, for Linux. Which list a system ships with is not in it.
- How often such a key is in fact never changed. The policy says "rarely", and I found no number and looked for none.
- Other makers' assistants on a schedule: not read.

## Sources

All read on 30 December 2026, at 12:32 UTC.

- The policy: [its page](https://riskmandate.ai/abp-vault-scheduled-job.html), and `data/grant.json`, `mandate.json` and `delta.json` in its vault
- [J1] [crontab, the file](https://man7.org/linux/man-pages/man5/crontab.5.html), Linux manual
- [J2] [crontab, the command](https://man7.org/linux/man-pages/man1/crontab.1.html), Linux manual
- [J3] [systemd.exec](https://man7.org/linux/man-pages/man5/systemd.exec.5.html)
- [J4] [systemd.resource-control](https://man7.org/linux/man-pages/man5/systemd.resource-control.5.html)
- [J5] [CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/), Kubernetes
- [J6] [Network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), Kubernetes
- [J7] [Service accounts](https://kubernetes.io/docs/concepts/security/service-accounts/), Kubernetes
- [J8] [Scheduled tasks in the cloud](https://code.claude.com/docs/en/routines.md), Claude Code. A research preview
- [J9] [Keys of service accounts](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys), Google Cloud
- [J10] [Best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), Amazon
- [J11] [Group managed service accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/group-managed-service-accounts-overview), Microsoft

`provenance.json` has the SHA-256 of each.
