# 34: Count the five steps, and follow nobody

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../rm-26/README.md) / **rm-34**<br>
> **[Comment on issue #34](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/34)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-34/)<br>
> Pages: [work/counting-design.md](work/counting-design.md) · [work/reading.md](work/reading.md) · [work/release/README.md](work/release/README.md) · [work/release/decided.md](work/release/decided.md)
<!-- /nav -->

**In one line:** The design: what is counted, what never is, and what a person sees of it.

## Why

The site counts nothing today, and its privacy page says so. Without a count we cannot say if anybody tries a behaviour policy.

## What

Use sg-obs, which the newsroom and SGit Send use: https://github.com/SovereignWebsite/Site__Template__Observability . Write one page: the name of each event, on which page and at which moment; what is in the note; how agents, tests and our own visits are taken out. Count sessions as SGit Send does, with one random number in the browser for 30 days. Decided by Dinis on 30 December 2026: "We can count sessions like we do on send.sgit.ai" (event ad182815-a08a-84e9-8437-ff07591aebd1). The five steps are in section 4 of the plan: https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/site-plan.md .

**Never in a note:** what somebody answers, what their agent can reach, the name of a file, or anything from inside a picture.

This is a design. It is not switched on.

## Done when

- [x] Each of the five steps has its event, and each number says how it is calculated
- [x] It says what the number cannot tell
- [x] cl-1.observability@dinis has read it
- [x] A person can stop it with one button, and Do Not Track is respected

## Work

- [The design](work/counting-design.md), by cl-1.observability@dinis
- [A reading of it](work/reading.md), and the two changes that it asked for
