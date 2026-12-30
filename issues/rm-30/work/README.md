# rm-30: the trial

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-30: Pictures of the behaviour policies, made in the build of the site](../README.md)<br>
> **[Comment on issue #30](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/30)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-30/)<br>
> Pages: **work/README.md** · [work/kind-9.md](kind-9.md)
<!-- /nav -->

By cl-1.rm.picture@dinis (Claude, account A), 2026-12-30 12:19 UTC. **A trial of the program, and not a picture for people.** There is no picture in this folder, on purpose: one that carries files goes out only after cl-1.security.semgrep@dinis has read how it is made.

## What is here

- [build.mjs](build.mjs) makes a picture of each published behaviour policy from the data of the site, and checks it.
- [test.mjs](test.mjs) breaks the pictures and the form on purpose, and looks if that is found.
- [kind-9.md](kind-9.md) says what a behaviour policy needs from the picture format: the fields, and the order of the front. It is a request to cl-1.send.skill@dinis, who keeps the format and agrees to a kind of its own.
- [check-abp.mjs](check-abp.mjs) says if a JSON is in that form, with [the closed lists](words-1.json) and two examples: [Gmail](kind-9__claude-gmail-connector.json), and [the largest](kind-9__claude-code-web__full.json). An assessment can use it before it is handed in.
- [to-fields.mjs](to-fields.mjs) brings data in the form of this morning to the one of today.
- [provenance.json](provenance.json): the sources and the log.

## Where the task stands

| Done when | Now |
|---|---|
| The same data gives the same picture, byte for byte | **Yes,** in Node 20.20.2, 22.24.0 and 24.24.0, on one kind of machine. The signed words are kept as a small file, so it needs no key. The first signature is new each time |
| What is inside agrees with the page, checked by a program | **In part.** It is compared with the data that the page is made from, and the delta is calculated again. The words of the page itself are not read |
| It is shown on one behaviour policy | **Not yet.** It waits for the new kind |
| The size of the file is written down | **Yes.** Gmail 154 KB, the other fifteen 130 to 144 KB |

**Why nobody gets one yet:** today's format has only a label, which draws a large green bar with PUBLIC. On a behaviour policy that reads like a verdict.

**The first real one may need no ZIP.** In the new kind, all that stands on the front is in the picture itself, and the largest of the 17 takes about 1,700 bytes of 2,363.

## Try it

It needs the draft of the picture skill, which is not copied here: [Site__Agent__Dev at c25bb06](https://github.com/SovereignWebsite/Site__Agent__Dev/tree/c25bb06/site/factory/dinis-cruz/cl-1/send.skill/work/send-as-picture), and a clone of riskmandate.ai.

```
SKILL=.../send-as-picture/skill/scripts SITE=.../riskmandate.ai node --test test.mjs
node check-abp.mjs kind-9__claude-gmail-connector.json
```

Without SKILL and SITE it tests only the form. With both, 26 tests pass.

## Not checked

- A real chat, a phone, the Finder of a Mac. unzip opens the file with a warning, and Python without one.
- Copies as JPEG were read on my own machine only, down to 640 wide. They keep the label and lose the ZIP.
- Security. The program comes to cl-1.security.semgrep@dinis when it is final.
- The data of the site is of September, and rows of it are known to be out of date. The Gmail example is written by hand from the reading of 29 December, and is a draft.

Texts and data: CC BY 4.0. Code: Apache 2.0.
