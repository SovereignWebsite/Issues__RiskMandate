# A GitHub Actions job: a first reading (rm-18)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-18: Assess GitHub Actions](../README.md)<br>
> **[Comment on issue #18](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/18)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-18/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Method v0.3. Public pages only: nothing was run on a runner. This is a first reading. It waits for a second reader of another account.

**The policy:** `github/actions-runner/ci`, version 2026-08-26, eight rows, all seen on a real run by its author on 26 August. **The product:** a job on a machine that GitHub hosts, with no agent in it.

## In short

1. **The eight rows still fit GitHub's own pages.** The oldest policy of the set is not the most outdated one.
2. **The one row that matters most depends on a line the reader must look up:** if the job can change the repository. In the run that was measured it could not. GitHub lets the owner choose, and the workflow file can change it.
3. **What it can read is missing: its own token and each secret that is given to it.** The person refused exactly that ("I did not want it reading credentials beyond its own token"), and no row answers it.
4. **GitHub changed five things by itself** between June and December. None makes a row wrong. Two of them narrow what a stranger can start.
5. **The front leaves out a promise:** "push the tag" was asked for and cannot be done.

## Which deployment

The policy describes one: a machine hosted by GitHub, Linux, a token that may only read. These others are common, and each changes a row:

| What differs | What changes |
|---|---|
| **The token may write.** The setting "read and write access for all permissions", or a line in the workflow file | It can change the repository: push, release, tag |
| **Secrets are given to the job** | It can read them, and send them out |
| **A pull request from a fork** | The token only reads, and there are no secrets [H3] |
| **The event `pull_request_target`** | The token may read and write, "even when it is triggered from a public fork" [H4] |
| **A machine of one's own** | "do not have guarantees around running in ephemeral clean virtual machines" [H5]. Then the word of the policy, "ephemeral", is not true, and the files are one's own |
| **An agent in the job** | GitHub's "agentic workflows", generally available since 28 October. Another policy |

## The token's first permissions

This is the question of the task.

- **A new repository in a personal account:** the token "only has read access for the contents and packages scopes" [H2]. So the measured case is today's default.
- **A new repository in an organisation:** it inherits what the organisation has set. For a new organisation that is reading too [H6].
- **An older repository or organisation:** GitHub's pages speak only of new ones. An older one may still have the wide setting. It must be looked up.
- **The setting is a start, not a limit:** "Anyone with write access to a repository can modify the permissions granted to the GITHUB_TOKEN" by editing the workflow file [H2].
- **The job cannot do this to itself while it runs.** The token is made before the job begins [H1].

So `boundary` is the right word for the job in this policy: the token is held by GitHub, outside the job. It is not a boundary for a person, or an agent, who may change the workflow file.

## The policy's eight rows

| Row | What it can do | What stands in the way | The policy says |
|---|---|---|---|
| `read.file.project` | **Yes** | Nothing | "none". **Agrees** |
| `write.file.project` | **Yes**, the copy on the machine | Nothing | "none". **Agrees** |
| `read.file.host`, `write.file.host`, `delete.file.host` | **Yes.** Linux and macOS machines run "using passwordless sudo" [H7]. It is the job's own machine, and it is thrown away | Nothing | "none". **Agrees** |
| `execute.process.host` | **Yes** | Nothing | "none". **Agrees** |
| `send.endpoint.world` | **Yes.** GitHub's own page says that a job can send secrets and data "to an external server" [H3] | **Next to nothing.** A list on the machine blocks some known bad addresses [H5], and the job is an administrator there | "none". **Agrees**, with this footnote |
| `write.repository.project` | **It can commit on the machine.** Nothing gets out with a token that only reads | **A boundary**: the token, held by GitHub | "boundary". **Agrees, for this deployment only** |

All eight agree. That is what measuring gives: the policy says what was seen, when and how.

## What is missing

| Capability | What it can do | What stands in the way |
|---|---|---|
| `read.credential.host` | **Yes.** GitHub writes: "the GITHUB_TOKEN and any referenced secrets can be harvested by a determined attacker" [H3]. A secret that no workflow names is not there | **Nothing, for what is given to the job.** Hiding secrets in the log is "not a true security boundary", in GitHub's own words [H3] |
| `authenticate-as.credential.tenant` | **Yes**, as the repository's app, with what the token allows. With `id-token: write` also at other services, if they trust it [H4] | **Nothing.** Corrected at 12:42 UTC: I had named the permissions of the token, and a permission is never what is in the way |
| `write.budget.tenant` | Each job uses the account's minutes. A job may run for 6 hours [H8] | **Not known.** The pages on billing were not read |

**And one without a word of its own:** what a job saves in the cache is used by later jobs. So something of it does stay after the machine is gone. GitHub narrowed this twice this year, below.

**The policy's own mandate refuses `read.credential.host`, and its grant has no row for it.** The front therefore counts it nowhere. For the reader it is the most useful line.

## What is "not reachable"

| The policy says it cannot | Read again |
|---|---|
| Your machine | **Still so**, on a machine that GitHub hosts. Not so on one's own |
| The repository, for writing | **Still so in this deployment.** It belongs to the token of this run, not to GitHub Actions |

## What was asked for and cannot be done

The person wants `write.repository.tenant`: when a release is cut, push the tag. With this token it cannot. The policy knows it, and says so in the mandate: "a gap you were counting on". The front says "Five you asked for", and does not say that one of the five fails.

**What the reader needs there:** "It cannot push your release tag. For that, one job needs `contents: write`." To give it to that job alone is what GitHub's syntax allows [H4]. Then that job is another deployment.

## Since 26 August, and shortly before

GitHub's own days, from its changelog [H9].

| Day | What GitHub changed | By itself? | A row changes? |
|---|---|---|---|
| 26 June | Jobs that a stranger can start only read the shared cache | Yes | No |
| 28 July | Runs that look malicious wait for a yes, in public repositories | Yes | No |
| 10 September | `cache-mode`: the owner sets what a job may do with the cache | No, a choice | No |
| 17 September | Rules for who and what may start a workflow | No, a choice | No |
| 28 October | Some Linux jobs run at Amazon, not only at Microsoft | Yes, for Free, Pro and Team | No. An address list of one's own may break |
| 28 October | A lock file for the actions that a workflow uses | No, a choice | No |
| 2 December | `pull_request_target` is blocked by default, in the public repositories concerned | Yes | No, but that deployment is gone there unless somebody allows it |
| 8 December | Alerts for secrets in the logs, for enterprises that pay for it | No, off by default | No |
| 18 December | A workflow can act as a GitHub App without a stored key (preview) | No, a choice | No. It widens what `id-token: write` can mean |

**So the policy is not out of date in what it says.** It is out of date in what it does not say.

## The front, as a stranger

- **"Eight it can do. Five you asked for. Three nothing bounds."** Of the eight, seven have nothing in the way. The three are those that were not asked for. That is right by the policy's own rule, and a stranger will read it as "five are bounded".
- **"8 of 8 rows were observed on the thing itself"** is the strongest line of all the policies. The day, 26 August, should stand next to it.
- **"The deployment" is a job without an agent.** Somebody who comes for an agent in GitHub Actions gets the wrong policy, and the front does not say so.

**The sentence and the switch** are in `front.json`.

## What I could not check

- Nothing was run. That the machine still answers as on 26 August is not shown: GitHub's pages agree with it.
- What an older repository or organisation has as its first permissions.
- Since when the first permissions are what they are.
- The costs, and what limits them.
- The measurement itself: I read the result in the policy, not the run.

## Sources

All read on 30 December 2026, between 12:27 and 12:28 UTC. GitHub's pages, except the policy.

- The policy: [its page](https://riskmandate.ai/abp-vault-github-actions.html), and `data/grant.json` in its vault
- [H1] [The token](https://docs.github.com/en/actions/concepts/security/github_token)
- [H2] [Settings of a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
- [H3] [Compromised runners](https://docs.github.com/en/actions/concepts/security/compromised-runners)
- [H4] [The words of a workflow file](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [H5] [Secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [H6] [Settings of an organisation](https://docs.github.com/en/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization)
- [H7] [The hosted machines](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [H8] [Limits](https://docs.github.com/en/actions/reference/limits)
- [H9] The changelog: [26 June](https://github.blog/changelog/2026-06-26-read-only-actions-cache-for-untrusted-triggers/), [28 July](https://github.blog/changelog/2026-07-28-github-actions-holds-potentially-malicious-workflows-for-approval/), [10 September](https://github.blog/changelog/2026-09-10-control-github-actions-cache-access-with-cache-mode/), [17 September](https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/), [28 October, Amazon](https://github.blog/changelog/2026-10-28-github-actions-adds-multi-cloud-compute-to-improve-reliability/), [28 October, lock files](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/), [2 December](https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/), [8 December](https://github.blog/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/), [18 December](https://github.blog/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/). The day that agentic workflows became generally available is from the changelog's list of titles only.

`provenance.json` has the SHA-256 of each.
