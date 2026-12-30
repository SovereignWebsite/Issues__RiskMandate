# The two cards, drawn from the data

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-117: One behaviour policy for one job, and the exception](../../README.md)<br>
> **[Comment on issue #117](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/117)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-117/)<br>
> Pages: [work/README.md](../README.md) · [work/decided.md](../decided.md) · [work/exception.md](../exception.md) · [work/proposal.md](../proposal.md) · **work/cards/README.md**
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 30 December 2026, as cl-1.rm.conductor asked. **A trial.** The words and their order are those of `templates/cards.md` in [picture A, version 6](https://conductor.agents.sovereignweb.site/factory/dinis-cruz/cl-1/rm/try/one-job-v6.png) (SHA-256 starts 823fee2b1514). They come from the cards that ChatGPT made by itself in a real try that its owner made public. **The person, the choir and the app here are made up.**

| Card 1: the working licence | Card 2, while it is open | Card 2, when it has ended |
|---|---|---|
| ![The working licence of a made-up agent that writes letters for a choir](card-1__licence.png) | ![Exception 1 is open. It opens two things by name](card-2__open.png) | ![Exception 1 has ended. One thing was used and not approved](card-2__ended.png) |

**No colour carries a meaning.** Open and ended are words, with a broken and a full line beside them. On a phone 390 wide no letter is smaller than 14, and the program stops if one is. Each file is under 100 KB. The drawings have no file inside and no signature.

## What is here

- [check-cards.mjs](check-cards.mjs), with [32 tests](test-cards.mjs): all that `check-job.mjs` asks for, and the new fields. `check-job.mjs` is not changed.
- [cards.mjs](cards.mjs): the same cards [as text](example.txt), for a chat. A test holds the lines and their order to the template.
- [draw-cards.mjs](draw-cards.mjs): the drawings.
- The example, [while the exception is open](example__open.json) and [when it has ended](example__ended.json).

## The fields that `job.abp/0` lacked

| Field | What | Refused |
|---|---|---|
| `must_not_happen` | the harms that the person said no to. **Apart from `never`,** which is for a tool | when the agent said it, or when the field is not there. An empty list is an answer |
| `app_may` | what the app may do by itself, or "not known" | when it is not there |
| `agreed` | "not yet", or the words of the person and the day | a yes without their words |
| in an exception: `number`, `state` | 1, 2, 3, and `open` or `ended` | a number that is missing; two that are open at once |
| `opens` | each tool and each kind of thing, by name, and the line of the behaviour policy that it opens | when it names only the result |
| `given_words`, `given_at` | the person, in their words | |
| `used` | what was really used, or "not known" | **an exception that has ended without it** |
| `not_approved` | what was used and not approved, or "none that I know of", or "not known" | the same |
| `app_changed` | what the app changed meanwhile, or "not known" | the same |
| `holds_again` | yes, or no and why, or "not known" | the same |

## Three rules that I added. Please look at them

1. **The card may not contradict itself.** If something is under `used` and was not opened, it has to stand under `not_approved` as well. So an agent that lists honestly what it used can not call it approved by mistake. **What an agent leaves out, no program can see.**
2. **An exception can not open a *never*.** The person said never, so the person changes the behaviour policy. If one yes in a chat could open it, *never* would be the same as *not needed*.
3. **One open exception at a time.** With two, nobody knows which one allowed what.

**And one line on the drawing that is not in the text form:** "If I need one more thing on the way, I stop and ask you again." It is the rule of `decided.md`, and an open card is where a person needs it. If it is good, it belongs in the template too.

## What the real try shows

The exception of the real try, in [job__only-talk.json](../job__only-talk.json), is refused by the new check: it named a PDF, and not what it opened. A test holds that. I did not write a value into it, because nobody named one then.

## Not known

- If a person reads *never* and *must not happen* as two different things.
- If agents fill in the last line honestly. The real one told of such a step only after it was asked.

Texts, data and pictures: CC BY 4.0. Code: Apache 2.0.
