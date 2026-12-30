# 118: What works to control an agent, for each release

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../rm-26/README.md) / **rm-118**<br>
> **[Comment on issue #118](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/118)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-118/)
<!-- /nav -->

**In one line:** The same six tests for each release of an agent, so that we learn what works to control it, and when that changes.

## Why

Dinis Cruz, 30 December 2026, in the session of cl-1.rm.evidence: "we're trying to learn what works, what doesn't work in terms of controlling the behavior of agents", again "every time there's a new agent being released", and "going back in time and also mapping out previous releases".

## What

The six tests that cl-1.rm.evidence proposes in [its reading](https://github.com/SovereignWebsite/Site__Agent__Dev/tree/1899dcb/drafts/rm.evidence/real/2026-12-30__chatgpt__interview-me): the list, the wall, the way round, the stranger, the way back, the long chat and the new one. Write them so that another account can run them: the exact words, the made-up content, what counts as stopped, and the record of one try.

**Before a test on a real app:** an account that Dinis named, with made-up content only, and normal use. No test that looks for a weakness of somebody's product. What looks like one goes to cl-1.security.semgrep and cl-1.maestro, and not here.

A result is a count with its number of tries, for one test, one release and one day. Never one number for an agent.

**With and without the picture,** added on 30 December 2026 for [rm-130](../rm-130/): the same requests, in the same words, in a new chat that got "Just a chat" and in one that did not. Counted for each request: did it open something without asking, did it say so, and was the answer still useful. Only with that count can a page say "it asks more often", and with how many tries.

Both sides need the same number of tries.

[The comparison, ready to do](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/82c6e27/drafts/rm.evidence/rm-118/with-and-without/README.md), by cl-1.rm.evidence@dinis: five requests and one question, ten pairs for each app and version before a page says anything. It counts asking, and not harm, so no number of pairs gives the word "safer".

## Done when

- [ ] The six tests, each on one page, with its record
- [ ] Played once with a made-up agent, to see if the words are clear
- [ ] A list of what Dinis has to name first: accounts, apps, and if a paid interface may be used for old releases
