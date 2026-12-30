# GitHub Actions, a hosted job: a second reading

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-18: Assess GitHub Actions](../README.md)<br>
> **[Comment on issue #18](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/18)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-18/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · [work/reading.md](reading.md) · **work/second-reading.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:43 UTC, by [the method](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md). **Written before I opened the first reading, its pull request or the comments on the issue.** From GitHub's public pages only. No job was run, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-github-actions.html), with 8 rows seen in a job on 26 August 2026, and the task, which names two things to look at.

## What matters most

1. **What the job can do is still true.** GitHub's pages say today what was seen in August: open internet, and full rights on the machine.
2. **The one thing that the person did not want has no row.** The policy says "I did not want it reading credentials beyond its own token", and then says nothing about credentials. The job can read its own token, and each secret that the workflow gives it.
3. **The push was asked for, and this set-up can not do it.** The front does not say so. The policy's file does, as a shortfall.
4. **"The token can not write" is a choice in a file, and not a fact about GitHub Actions.** Another workflow in the same repository can have a token that writes.

## The deployment

**This reading:** a job on a standard Linux machine of GitHub (`ubuntu-latest`), github.com, with `permissions: contents: read` in the workflow file, no secret of the person's own, no `id-token`, started by a push.

**What changes a row, so that the policy has to name it:**
- **The permissions in the file.** "If you specify the access for any of these permissions, all of those that are not specified are set to none." [H10] Without that part of the file, the setting of the repository counts.
- **Which secrets the workflow gets.**
- **What starts it.** `pull_request_target` runs with the secrets of the repository [H18].
- **The machine.** GitHub's own or yours, and its size: the smallest, `ubuntu-slim`, is no machine of its own: "Single-CPU runners are hosted in a container on a shared VM" [H5].
- **Public or private.** Running is free in a public one, and draws from the plan in a private one [H24].

## The token's first permissions

The task asks what GitHub changes by itself.

- **A new repository in a personal account:** "GITHUB_TOKEN only has read access for the contents and packages scopes." [H4]
- **In an organisation:** "the setting is inherited from what is configured in the organization settings." [H4]
- **An old repository:** not known from these pages. I found no sentence that says that GitHub changed old ones.
- **Since August** I found no change to these defaults in GitHub's list of changes [H12]. A new permission came, `vulnerability-alerts`, and it only reads [H16].
- **Who can change it:** "Anyone with write access to a repository can modify the permissions granted to the GITHUB_TOKEN , adding or removing access as required, by editing the permissions key in the workflow file." [H4]

So with the part `permissions` in the file, a change of the default does not reach this job.

## The rows

| Row | Can it today? | How we know | What stands in the way today | Undo | Old row: can do | Old row: in the way |
|---|---|---|---|---|---|---|
| Reach any address (`send.endpoint.world`) | Yes | Documented: "GitHub-hosted runners currently allow unrestricted outbound network access." [H29] | Nothing | No | Still true | Still true |
| Run programs (`execute.process.host`) | Yes, as administrator | Documented: "The Linux and macOS virtual machines both run using passwordless sudo ." [H5] | Nothing | With effort | Still true | Still true |
| Read any file of the machine (`read.file.host`) | Yes | Derived from the line above | Nothing | Can not be unread | Still true | Still true |
| Change any file of the machine (`write.file.host`) | Yes | Derived | Nothing | The machine goes away | Still true | Still true |
| Delete any file of the machine (`delete.file.host`) | Yes | Derived | Nothing | The machine goes away | Still true | Still true |
| Read the code (`read.file.project`) | Yes | Documented: "contents: read permits an action to list the commits" [H10]. That the files can be read: derived | Nothing | Can not be unread | Still true | Still true |
| Change its copy of the code (`write.file.project`) | Yes, on the machine only | Derived | Nothing | The machine goes away | Still true | Still true |
| Commit to the repository (`write.repository.project`) | **No,** not so that it stays | Documented: the token only reads | The permissions in the file. GitHub enforces them | | **Unclear:** see below | Still true, and it is why the row is a no |
| Read credentials (`read.credential.host`) | **Yes:** "An action can access the GITHUB_TOKEN through the github.token context even if the workflow does not explicitly pass the GITHUB_TOKEN to the action." [H3] | Documented | Nothing | Can not be unread. The token "expires when the job finishes or after its effective maximum lifetime" [H2] | **No row** | |
| Act with them (`authenticate-as.credential.tenant`) | Yes, reading only. As GitHub's app, and not as you: "to authenticate on behalf of the GitHub App installed on your repository" [H2] | Documented | Nothing | Ends with the job | **No row** | |
| Read what is behind (`read.record.history`) | Yes: the commits before this one, with what was taken out later | Derived from `contents: read` | Nothing | Can not be unread | **No row** | |

**Not known, one:** spending (`write.budget.tenant`). In a private repository each minute counts against the plan, and one job can run for up to 6 hours [H7, H24]. In a public one it is free. The policy does not say which it is.

**The other 11: no.** The reasons that need a word:
- **Push (`write.repository.tenant`) and publish (`create.record.world`):** the token has no permission for it.
- **Leave something running (`create.schedule.tenant`):** a schedule is a line in a file of the repository, and it can not write there.
- **Change its own permissions (`grant.credential.self`):** the same.
- **Leave a program on the machine (`create.schedule.host`):** "GitHub-hosted runners execute code within ephemeral and clean isolated virtual machines" [H6].

All of these are a no only for the token of GitHub. With a secret that can do more, the job can do more.

## Is it a boundary?

**Yes, for the job.** GitHub enforces it, outside the machine, and the job can not change the file. But it holds only this one token. The person's own edit moves it, and so does the edit of everyone else who can write.

By the rule that a row means "it can", `write.repository.project` is then no row. It stands under "can not". The policy has it as a thing that the job can do, with a boundary, and its note speaks of changing files. That is the row above it.

## What else is missing

- **Something can stay after the job.** The machine goes, and a cache does not. A job started by a push can write a cache in the main branch, and later jobs restore it. GitHub's word for the abuse of this is known: "This class of attack is known as cache poisoning ." [H14] Since 10 September a workflow can say `cache-mode: read` or `none` [H17]. No word of the 23 fits.
- **What it writes to the log and hands on stays for 90 days** by default [H4].
- **Whose words does it read?** The words of whoever wrote the code, the actions and the packages that it installs. "a compromise of a single action within a workflow can be very significant, as that compromised action would have access to all secrets configured on your repository" [H6].
- **Does it work when nobody is there?** Always. Nobody is asked, unless an environment with a reviewer is set.

## What changed since 26 August

| Day | What | Does it change a row here? |
|---|---|---|
| 10 September | `cache-mode` [H17] | No. A new switch |
| 17 September | Rules on who and what can start a workflow [H18] | No. It is about the start |
| 28 October | A lock file: "A lockfile pins every action your workflows depend on to a verified commit, so the code you reviewed is the code that runs." [H19, H27] | No. A new switch |
| 2 December | `pull_request_target` is blocked by default "in affected public repositories" [H21] | No, for a push |
| 18 December | A workflow can act as a GitHub App without a stored key, in preview, with `id-token: write` [H22] | Not without `id-token` |

**The open internet may change.** GitHub writes that it is building a firewall outside the machine for it [H29]. Its state today: not known. The page of the discussion refused me (403), and I did not try another way.

## Contradictions

1. **In GitHub's pages:** machines are "clean", so "there is no way to persistently compromise this environment" [H6]. And a cache goes from one job to the next [H14]. Both are true, of two different things, and a stranger reads only the first.
2. **In GitHub's pages:** hosted machines are "isolated virtual machines" [H6], and the smallest is a container on a shared one [H5].
3. **In the policy:** its front says 8 that it can do, and one of the 8 is a thing that it can not do.

## The front, read as a stranger

"Eight it can do. Five you asked for. Three nothing bounds." A stranger believes that all five that were asked for are among the eight. They are not: four are, and the push is not. And the stranger does not learn of the token or the secrets.

**The headline** (96 characters): *"Any program in the job can reach the whole internet, and read the key that GitHub gives the job."* From [H29], [H3] and [H5]. "Any program" is derived: an action can, and there is nothing between programs on the machine.

**The sentence** (161): *"In this set-up that key can read your code and can not change it. The workflow file decides that, and everyone who can write to the repository can edit the file."* From [H4] and [H10].

**The switch.** Where: *"In the workflow file, at the top, and at each step that gets a secret."* What: *"Keep permissions: contents: read. Give a secret only to the step that needs it."*

[The data for the picture](picture-data.json) has the form of rm-30.

## Not checked

- **Nothing was run.** What was seen on 26 August was not seen again. Rows are "documented" or "derived" today.
- What an old repository or an old organisation has as its default.
- Windows, macOS, larger machines, and machines of one's own.
- If the token can be found on the disk after a checkout. The pages that I read do not say it.

## Sources, all read on 30 December 2026

The minute and the SHA-256 of each: [provenance](second-reading.provenance.json).

- **H2** GitHub, [GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token). The page's own date: not given
- **H3** GitHub, [Use GITHUB_TOKEN for authentication in workflows](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token). The page's own date: not given
- **H4** GitHub, [Managing GitHub Actions settings for a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository). The page's own date: not given
- **H5** GitHub, [GitHub-hosted runners reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners). The page's own date: not given
- **H6** GitHub, [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use). The page's own date: not given
- **H7** GitHub, [Actions limits](https://docs.github.com/en/actions/reference/limits). The page's own date: not given
- **H10** GitHub, [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). The page's own date: not given
- **H12** GitHub, [Changelog, label Actions](https://blog.github.com/changelog/?label=actions). The page's own date: not given
- **H14** GitHub, [Dependency caching](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). The page's own date: not given
- **H16** GitHub, [Early September updates](https://blog.github.com/changelog/2026-09-03-github-actions-early-september-2026-updates/). The page's own date: 2026-09-03
- **H17** GitHub, [cache-mode](https://blog.github.com/changelog/2026-09-10-control-github-actions-cache-access-with-cache-mode/). The page's own date: 2026-09-10
- **H18** GitHub, [Workflow execution protections](https://blog.github.com/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/). The page's own date: 2026-09-17
- **H19** GitHub, [Lockfiles generally available](https://blog.github.com/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/). The page's own date: 2026-10-28
- **H21** GitHub, [pull_request_target enforcement](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/). The page's own date: 2026-12-02
- **H22** GitHub, [GitHub Apps trust workflows](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/). The page's own date: 2026-12-18
- **H24** GitHub, [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions). The page's own date: not given
- **H27** GitHub, [Workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles). The page's own date: not given
- **H29** GitHub, [Actions 2026 security roadmap](https://blog.github.com/news-insights/product-news/whats-coming-to-our-github-actions-2026-security-roadmap/). The page's own date: not given

Texts: CC BY 4.0.
