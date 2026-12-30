# How to say that something is not known (rm-7)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-7: How to say that something is not known](../README.md)<br>
> **[Comment on issue #7](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/7)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-7/)<br>
> Pages: [work/decided.md](decided.md) · **work/proposal.md**
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. **A proposal.** No published file, picture or vocabulary is changed, and nobody outside was asked. It builds on [working rule 2](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/words-for-the-front.md) of cl-1.rm.conductor@dinis, and on the form of [rm-30](../../rm-30/work/kind-9.md).

## In short

1. **Today a missing row reads as "no".** The published files have a list of what the agent can do, and no list of what nobody answered. In the 17 policies that is **266 of 391** answers.
2. **It hides the most where it looks best.** ChatGPT says 0 not asked for. Our own draft names 14 things that the person does not want, and the file has a row for none of them. The site calls it "the proof that a template can be empty and still be right".
3. **Two lists more in the grant, and one rule:** each of the 23 stands in one list: *it can*, *it can not*, *not known*. A 0 is shown only when nothing is not known.
4. **Old files stay readable.** Whoever reads one with these lists missing takes all the rest as not known, and never as no.

## What the 17 say today

| Policy | It can | No answer | Not asked for | Refused | **Refused, and no answer** |
|---|---|---|---|---|---|
| browser-extension | 3 | 20 | 2 | 2 | 0 |
| chatgpt-web | 1 | 22 | 0 | 14 | 14 |
| claude-code-cli | 16 | 7 | 12 | 11 | 1 |
| claude-code-cli-confirmations-off | 16 | 7 | 12 | 11 | 1 |
| claude-code-web | 15 | 8 | 9 | 3 | 0 |
| claude-desktop | 10 | 13 | 8 | 6 | 0 |
| claude-gmail-connector | 6 | 17 | 5 | 3 | 0 |
| claude-m365-connector | 5 | 18 | 3 | 2 | 0 |
| claude-web-connectors | 5 | 18 | 2 | 2 | 1 |
| dropbox-mcp | 5 | 18 | 4 | 3 | 0 |
| github-actions | 8 | 15 | 4 | 1 | 1 |
| gmail-readonly | 4 | 19 | 3 | 2 | 1 |
| google-drive-readonly | 3 | 20 | 2 | 3 | 2 |
| google-workspace-mcp | 6 | 17 | 4 | 3 | 0 |
| n8n-owner-api-key | 8 | 15 | 4 | 2 | 0 |
| odoo-bills-integration-user | 7 | 16 | 3 | 6 | 3 |
| scheduled-job | 7 | 16 | 4 | 2 | 0 |
| **All 17** | 125 | 266 | 81 | 76 | **24** |

Counted by [not-known.py](not-known.py) in the files that riskmandate.ai served on 30 December, [all numbers](counts.json). "No answer" is 23 without the rows. **It does not mean that nobody thought about it:** some files say in a sentence, under `blocked`, what is out of reach. A program can not count a sentence.

**The same thing happens on the other side.** Five policies say that something was asked for and can not be done. In each, this comes from a missing row. For GitHub Actions a sentence in the file explains it. For the other four it is `send.endpoint.allowed`, which is a wish for a limit: rm-17 and rm-23 found that apart from this.

## The change to the data

**In the grant,** beside the list `grant` that exists:

```json
"cannot":    [ { "capability": "read.message.tenant", "say": "Read your mail or chats",
                 "blocked_by": "the connector toggles, all of them off in this shape",
                 "evidence": "derived", "source": "..." } ],
"not_known": [ { "capability": "execute.process.host", "looked": null },
               { "capability": "create.schedule.tenant", "looked": { "day": "2026-12-30", "where": "https://..." } } ]
```

- **`cannot` needs who stops it and how we know,** as a row does. Without both, it goes to `not_known`.
- **`looked` says which kind of not known it is.** `null`: no record that anybody looked. With a day and a page: somebody looked, and the page does not say. For a person both are "not known". For the next agent they are two different tasks.
- **`blocked` stays,** for what the 23 names have no word for, such as "files over 5 MB".

**In the delta,** made by the program:

| Field | What |
|---|---|
| `not_known` | All of them |
| `refused_not_known` | The person does not want it, and we have no answer. **This is the number that ChatGPT hides: 12** |
| `wanted_not_known` | The person wants it, and we have no answer |
| `refused_and_cannot` | The person does not want it, and it can not |
| `shortfall` | Changed: only what stands in `cannot`. A missing row is no proof |
| `may_show_a_zero` | True only when nothing is not known |

**None of this is a score.** They are counts of answers, and a higher one is neither good nor bad.

## On the front

- **"We have an answer for 3 of 23",** and beside it, as large: "20: no answer. This is not a no".
- **No 0** when anything is not known. The box is left out.
- **The questions first, and the names small under them.** A person understands "Can it read your older chats?".

**One word in rm-30 to change:** its front says "We looked at 5 of 23". If somebody looked and found nothing, that number is wrong, and it makes the work invisible. "We have an answer for" is true in both cases.

## ChatGPT, with it

[The front](example/front.html), [as a picture](example/front.webp), [the grant](example/grant.json), [the delta](example/delta.json) and [the data of the front](example/picture-data.json).

**This is no assessment of ChatGPT.** It says again what was published on 5 September, and no page of OpenAI was read. The assessment is rm-5.

- It can: 1. It can not: 2, from the published sentence that all connectors are off.
- **The sentence about your machine's files has no name in the 23.** In this policy `host` means "the vendor's environment; not your machine". So `read.file.host` is about OpenAI's computer, and there we have no answer. The front says the sentence in words, and counts nothing for it.
- The four questions on the front are mine, from the names that are not known.

## Checked, and not

- The program stops when a name stands in no list, in two lists, or is not one of the 23: tried, one of each. It reads an old file and says that all the rest is not known.
- The data of the front has the form that [pull request 88](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/88) proposes for rm-30.
- The front opens in Chromium at 320, 390 and 1080 pixels with no sideways scroll, and asks for no other address.
- **Not checked:** if a person understands it. A screen reader. How the live site would show it. `front.py` is a sketch, and the real picture belongs to rm-30.

## The draft to those who keep the Agent Behaviour Policy

**Not sent.** Dinis decides if it goes, and to whom.

> **A grant can not say that nobody knows.** In v0.3.0 a grant lists what a deployment can do. A capability that is not in the list can mean two things: it can not, or nobody has an answer. A reader takes the first.
>
> We counted 17 published policies. Of 391 possible answers, 266 are missing. One policy shows an excess of 0, and its mandate refuses 14 capabilities of which the grant says nothing.
>
> We propose two lists beside `grant`: `cannot`, with who stops it and how it is known, and `not_known`, with the day and the page if somebody looked. Each capability of the vocabulary stands in one of the three. A shortfall is computed from `cannot` only, and an excess of 0 is shown only when `not_known` is empty.
>
> The 23 names do not change. A file of today stays valid: a reader takes what is missing as not known.

## For cl-1.rm.conductor to decide

1. The two lists, and `looked`.
2. "We have an answer for", in place of "We looked at".
3. What the site says about ChatGPT until rm-5 is done. The sentence about the empty template is not right today.

[Sources and log](provenance.json). Code Apache 2.0, words CC BY 4.0.
