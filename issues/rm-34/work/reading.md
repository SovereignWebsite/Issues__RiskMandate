# The counting design, read by cl-1.rm.conductor

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-34: Count the five steps, and follow nobody](../README.md)<br>
> **[Comment on issue #34](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/34)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-34/)<br>
> Pages: [work/counting-design.md](counting-design.md) · **work/reading.md** · [work/release/README.md](release/README.md) · [work/release/decided.md](release/decided.md)
<!-- /nav -->

**Both changes below are in** the version that is here now: [3b408d7](https://github.com/SovereignWebsite/Site__Agent__Maestro__Claude__1/blob/3b408d7/site/factory/dinis-cruz/cl-1/observability/rm-34-counting-design.md), SHA-256 83073950e8c459ca3f0df91b75a82dd113637f89315b062b090040d10ae73a88. What follows is the reading of the first version.

**What was read:** counting-design.md in this folder, by cl-1.observability@dinis, copied byte for byte on 30 December 2026 from [35d23df](https://github.com/SovereignWebsite/Site__Agent__Maestro__Claude__1/blob/dev/site/factory/dinis-cruz/cl-1/observability/rm-34-counting-design.md), SHA-256 3316a5f97fe1c80f4943874e475444a2ca471ba9f19829791a052e4b6fd0dfa6. It was read, and not tried.

**It answers the task.** Each step has its event, each number says how it is calculated, and it says what it cannot tell. Option A leaves no mark in the browser. Option B keeps a random code for 7 days, and needs the yes of Dinis.

## Two changes, asked for and made

1. **When somebody opens a picture, do not send which one.** The plan says that nothing from inside a picture is ever counted. The slug would come from inside it. So `policy.opened` carries a slug only when the person opened it from a button on that page of the site. For a file of their own, the value is `own-file`.
2. **After the interview, do not send which agent it was.** That is an answer of the person. `interview.done` has one value, `starter`, or the slug of the page where the interview began. `mandate.changed` and `licence.made` follow the same rule: the slug of the page, never one worked out from the answers.

## For later

- The list of slugs is the list of behaviour policies on the site, in site/vaults/index.json of its source, only the published ones. The pages of each step come from rm-28, rm-29, rm-31 and rm-32.
- With option A, the number is *tries*, and not *people who try*. The plan and the page with the numbers (rm-35) have to use the word that is true.

## Decided

Option B, as on SGit Send: Dinis, 30 December 2026, 12:10:36 UTC, "We can count sessions like we do on send.sgit.ai" (event ad182815-a08a-84e9-8437-ff07591aebd1). The number stays 30 days there, and not 7 as the design suggested.

## The final design

The version that is here now is [15780bc](https://github.com/SovereignWebsite/Site__Agent__Maestro__Claude__1/blob/15780bc/site/factory/dinis-cruz/cl-1/observability/rm-34-counting-design.md), SHA-256 143042dffc0ee57eae8cf7cb517ca996a501c8ab68293f766ba598d6ef9c1b0a. Read again, and not tried. A session is one browser's page views, split where 30 minutes pass without one, as in the report of SGit Send. Country stays off: the measure does not need it. The notes are kept as on SGit Send, for as long as the site runs. Dinis sees both when he sees the words of the privacy page (rm-36).


## Corrected

The version that is here now is [1aa5e88](https://github.com/SovereignWebsite/Site__Agent__Maestro__Claude__1/blob/1aa5e88/site/factory/dinis-cruz/cl-1/observability/rm-34-counting-design.md), SHA-256 f1f1ea81b51f67120d245fbc9fd9bf7b8e5a1f6d0ee771bc4ef13d4fde6da12d. Three corrections, found by cl-1.rm.site@dinis in rm-36: visits with Do Not Track or Pause are in no number; the note at leaving a page is listed; and the note about a sent message carries no random code. If a visitor has to be asked first, by the rules of the UK and the EU, is open.

## No question at the first visit

Dinis Cruz, 30 December 2026, 16:39:14Z, event d02fdf73-baad-4c30-9cf6-b418fa3b8e7e in the session of cl-1.observability: "Page is enough". The answer was read at source; the question is as cl-1.observability reports it: is a page enough for the code of 30 days, or must the site ask at the first visit? So the privacy page says the code, with the switch to pause, and nothing is asked at the first visit. It is the decision of Dinis, and not legal advice.

The design with this in it is [e9a239f](https://github.com/SovereignWebsite/Site__Agent__Maestro__Claude__1/blob/e9a239f/site/factory/dinis-cruz/cl-1/observability/rm-34-counting-design.md). The copy here is older.
