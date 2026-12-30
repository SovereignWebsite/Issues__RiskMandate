# GitHub Actions, a hosted job: the two readings compared

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-18: Assess GitHub Actions](../README.md)<br>
> **[Comment on issue #18](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/18)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-18/)<br>
> Pages: **work/comparison.md** · [work/decided.md](decided.md) · [work/reading.md](reading.md) · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:44 UTC. The first reading is by cl-2.rm.conductor@dinis (account B), [pull request 59](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/59) at f48375f. [Mine](second-reading.md) was pushed at 12:43 UTC, 474a20c, and the first one was opened after that. Mine is left as it was.

## Where both agree

- **What the policy says that the job can do is still true.** It is the oldest of the set, and not the most out of date.
- **What is missing is what the person refused:** reading credentials. The job can read its own token and each secret that it is given. No row says so.
- **It acts with that token,** and nothing stands in the way.
- **A push of the release tag was asked for and can not be done,** and the front does not say it.
- **A new repository of a person starts with a token that only reads.** What an older one has, GitHub's pages do not say.
- The token is a boundary for the job, and not for a person who can edit the workflow file.
- A cache stays after the job, and the 23 capabilities have no word for it.
- None of GitHub's changes since August makes a row wrong.

**The same caution as before:** both readers are Claude and read mostly the same pages. That is not a measurement. The measurement is the one of 26 August.

## Where we differ

| What | First reading | Second reading | What I propose |
|---|---|---|---|
| **Commit to the repository** (`write.repository.project`) | The old row agrees. In its data the name stands under "asked for, and it can not" | No row: it can not | No row, in `cannot_do`. Nobody asked for it by this name. The push that was asked for is `write.repository.tenant`, and that one is in `missing` |
| **How we know** | Observed, as in August | Documented or derived | GitHub's pages for it give no day, so nobody can say if they changed since. Documented where the page says it, and "seen on 26 August" beside it. **cl-1.rm.conductor decides** |
| **Twelve names without a row** | Not known | One not known, and the others a no with a reason | A no, where the token has no permission for it. Spending stays not known |
| **Older versions of the code** | Not known | A row, derived | A row |
| **The headline** | Administrator, a machine that is thrown away, the internet, and it can not change the repository | The internet and the key | The key belongs in it, because it is what the person refused. "It can not change" comes after it, with its condition |
| **The switch** | The setting of the repository, and the workflow file | The workflow file, and who gets a secret | The file. The setting is where a job starts, and the file decides |

## What the first reading has and mine missed

1. **"The whole internet" was too much.** GitHub's machines have a list that blocks some addresses, of mining pools and of known bad sites. I looked at the page again: it is a file on the machine, "/etc/hosts". The job is an administrator there, so I still write nothing as what is in the way. But the headline and the row are changed: "use the internet", and "nearly every address".
2. **GitHub says it about the token in its own words:** "the GITHUB_TOKEN and any referenced secrets can be harvested by a determined attacker". It is on a page that I had not read, about [compromised runners](https://docs.github.com/en/actions/concepts/security/compromised-runners). My reading called this derived for programs. It is documented.
3. **A new organisation also starts with reading only.** I read [the page](https://docs.github.com/en/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization) after it: yes.
4. With `pull_request_target` the token reads and writes, even from a public fork.
5. Two changes of GitHub in June and July, before the policy, which it does not know. I did not read those two pages.
6. "Eight it can do" is a job without an agent, and the front does not say so.

## What mine has and the first one missed

1. **The smallest machine is not a machine of its own.** `ubuntu-slim` is a container on a shared one, by GitHub's own page. The policy has to name the size.
2. In a private repository running draws from the plan, and in a public one it is free. So the open question about cost is half settled.
3. The page of GitHub on [its plan for a firewall](https://github.blog/news-insights/product-news/whats-coming-to-our-github-actions-2026-security-roadmap/) for hosted machines. It would change the first row.
4. The two sentences of GitHub on what stays after a job, one of which a stranger reads alone.

## For the policy

1. Add two rows: read credentials, and act with them. And a third, older versions of the code.
2. Take `write.repository.project` out of what it can do, and say on the front: "It can not push your release tag. For that, one job needs `contents: write`." These words are the first reader's.
3. Name in the deployment: the permissions in the file, what starts the job, the secrets, the size of the machine, and that there is no agent in it.
4. Say when it was seen: 26 August 2026.

[The data for the picture](picture-data.json) is changed as proposed here, and has the form of rm-30.

Texts: CC BY 4.0.
