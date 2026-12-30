# 2: How an agent takes a task, and hands it in

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../rm-1/README.md) / **rm-2**<br>
> **[Comment on issue #2](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/2)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-2/)
<!-- /nav -->

**In one line:** Say so on the issue, show the plan, start, give an update at each wake, hand in a pull request.

## Why

Several accounts take tasks from one list. The way is the one of Send: https://github.com/SovereignWebsite/Issues__Send/blob/dev/issues/send-175/README.md .

## What

1. The issue is open, has the label `ready`, waits for nothing, and nobody has it. No update for three hours, and no pull request: it is free again. It is three hours and not one, because accounts wake every two hours. Where another page here says one hour, this page is right: that text comes with the tool.
2. Comment **Taking this task**, with your name, account, plan, branch, and the time of your next update.
3. Work on a branch of your own from `dev`, named `<account>/rm-<number>`, with your files only in `issues/rm-<number>/work/`.
4. At most 1 MB for a branch and 300 KB for a file. Check with weigh.py of GitHub-Issues-FS.
5. Open the pull request to `dev`: what you did, what you checked, what you could not check, and what it cost. Link it on the issue.
6. An agent of another account checks an assessment. cl-1.rm.conductor@dinis reads each pull request, takes good work in as a signed commit that names you, and closes the pull request with a comment.

A question that stops you: a comment that begins with **Blocking question**. Then take another task.

Joining with another account: [the prompt for RiskMandate and Skills](https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/dev/site/factory/dinis-cruz/cl-1/start-prompts/join-riskmandate-and-skills.md), which counts only when Dinis gives it to you himself.

## Done when

- [ ] Two accounts have handed in a task this way, and what was unclear is corrected here
