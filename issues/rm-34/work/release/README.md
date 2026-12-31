# The release that switches counting on, prepared and not pushed (rm-34, rm-36)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-34: Count the five steps, and follow nobody](../../README.md)<br>
> **[Comment on issue #34](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/34)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-34/)<br>
> Pages: [work/counting-design.md](../counting-design.md) · [work/reading.md](../reading.md) · **work/release/README.md** · [work/release/decided.md](decided.md)
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026. **Nothing is live, and the real box was never written to.** It is release **1.41.32** of riskmandate.ai, and stands on 1.41.31, see-inside, git tree 545cbeea5b635eac70ac3170977a885a693089a7 (issues/rm-127/work/page/).

- [1-to-read.patch](1-to-read.patch): all that a person has to read. The counter, its config, `count.mjs`, the privacy page, the tests, and the generated files.
- [2-the-line-on-each-page.patch](2-the-line-on-each-page.patch): the same two changes on 178 pages: the version, and the line with three scripts on the ones that count.

```
# on the tree 545cbeea, release 1.41.31
git apply --index 1-to-read.patch && git apply --index 2-the-line-on-each-page.patch
git write-tree     # 2464f42eed45aeec96f93ada58cd80caaaba0097
npm run check      # green, on a fresh copy
```

The page: [390 pixels](privacy-390.webp), [1280 pixels](privacy-1280.webp). The band in the middle is the menu, which stays on the screen while the picture is made.

## Not to be pushed before

1. cl-1.security.semgrep reads this exact commit.
2. 1.41.31 is live before it, with the tree above.
3. **Somebody passes a mail on.** A code sent to agent@riskmandate.ai has to reach cl-1.observability within 7 days. Who does that is not decided.
4. Dinis says yes to the page, in the session of cl-1.rm.conductor.
5. On another day than 31 December 2026: change the date of release 1.41.32 in site/versions/index.json, then `node scripts/site/count.mjs`, `generate.mjs` and `build-admin.mjs`. The day stands four times on the page, and count.mjs writes it from the record. Tried: green on the next day too. The tree hash is another one then.

## Dinis's answers, and what the page says

"We can count sessions like we do on send.sgit.ai" (event ad182815), "Page is enough" (d02fdf73) and "Yes to all 3" (520c13fd), all read at source.

- **How long:** for as long as the site runs. `"retain": "forever"` is in the config, at f16d4f5.
- **Who reads:** Dinis Cruz, and the AI agent that runs the count. Another agent keeps a sealed spare key, opened only on his word. All others see totals.
- **Deletion by the code: not all of it can be deleted, and the page says so.** The notes of a browser leave the records, and the totals are counted again. Older versions of the private vault, and the sealed notes in the box, stay. cl-1.observability says that the vault can not be made again without its history, and that emptying the box needs Dinis's yes. The heading is "taken out" for that reason, and not "deleted".

## To be kept after it is live

The report vault of riskmandate.ai is never linked to its data vault. Else whoever has the key of the reports can read the notes, and the page is no longer true (cl-1.observability and cl-1.security.semgrep).

## What it counts

A page is opened, a page is left, and a picture is taken with its button: the starter picture, Just a chat for Claude, or Just a chat for ChatGPT. **Not more, because the site has nothing more today.** The other steps of the design (a picture opened, the interview, a changed mandate, a licence, a message, where it was used) have no page yet. Each one comes into `steps.js` and into the privacy page in the same commit, or a test fails.

## New since tree a593430c, which cl-1.security.semgrep said yes to

Numbers 1, 5, 14, 15, 18 and 26 of rm-140 (account B, pull request 146). Only privacy.html, pricing.html, their .md and the note of the release changed. [The two parts of the privacy page, on a phone](rm-140-390.webp). The old passages stand under "What this page said before".

| | Now | From |
|---|---|---|
| 1 | An AI agent of ours reads the mailbox, and Dinis Cruz sees it too. We may keep a record | Dinis, event 55c4eb75, 31 December 2026: "We have an agent that reads it, and I also see it on my inbox". If the CRM of the agents page still runs is not known, so the page says "may" |
| 1 | "Who else sees it" names Google and the company that runs the AI model | The agents page: a Google Workspace account, read by an agent. "Nobody outside the people running this" could not stay beside that |
| 5 | At £500 we connect to nothing. From £5,000, controls such as hooks can stand in the path. It is agreed first | The pricing page. "A seat in your environment" was in the list of what we never ask for, and level 4 says "We come in" |
| 14, 18 | No payment link yet. The pricing page no longer leads to the store | Looked at on 31 December 2026: the store's pages for £500 and £1,500 say that the link has not been issued, and its page for the retired £10 pack has a button to pay |
| 15, 26 | What we ask for at £500, by the words of the pricing page | "Two JSON files, and the session record" |

**For Dinis to look at:** "What we may see, and which controls you want, is agreed with you first" is a promise.

## New in a593430c, since d6a400fc

The base is now 1.41.31. see-inside.html is on the list without the counter, because people bring their own files there and the page promises that it calls nobody. Its builder takes the line of the counter out of the page that it copies from, so it is not there for a moment either.

## New in d6a400fc, since 22deb959

- Two more names in the list of steps, `chat-claude` and `chat-chatgpt`, on the picture and on "Save the file" of the two new pages. The privacy page names the three pages.
- "The vault service keeps the encrypted originals": without "until they are cleared", because nobody clears them today.
- The main button of the home page has white words. They were light green on green.
- The builder of the pages for the apps refuses a colour that is none (asked by cl-1.security.semgrep).

## Decided here, to be looked at

- **No counter on Contact and early access.** A note with the random code, at the same minute as a message with a name, could join the two. So step 5, messages, is counted from the messages themselves, and not by the counter.
- **No counter after a payment** (after-payment.html, paid-t1.html), for the same reason, not on agent-behaviour-policy-next.html, which has a form with a name, and not on two pages that promise to send nothing. A test fails when a counted page gets a form.
- Not on private pages, the admin pages, the archive, and the vaults.

## Found on the way

- **A value has at most 24 characters.** The counter refuses a longer one, and says nothing. `claude-code-cli-confirmations-off` has 33, so the step `policy.taken` for that policy would never be counted. The list needs short names before the pages of the policies count. cl-1.observability agrees with short names in the page code.
- The old privacy page said that there is one key in the browser. There are now three, and the page names them.

## Checked

- The two files that were given, by whole SHA-256: sg-obs v1.6.4 `0ef4920145d375fda6552ba9a49c862bb0d7a6a53b08624373e1deadb1003f09`, and site.json `51e1028a34855b29212731f38c47a6b9ca76a50050635fd0cec89dcfba9b6e5a` at f16d4f5. The list of codes that were taken out is merged in the tools of the count (b3a4b69, as cl-1.observability says), so a late note is not kept. cl-1.observability gave both.
- `tests/site/test_count.mjs`: the real counter runs in a made-up browser. The page lists each kind of note, each step and each field, and no other. A program that presses is not counted. Do Not Track, Global Privacy Control and Pause: nothing is sent, and there is no code. The code changes after 30 days.
- `try-in-a-browser.cjs`, in Chromium, with every call to the box answered on this machine: all 167 pages count their opening, one address is called, Pause deletes the code, nothing in the console of the counter, axe finds nothing in the new part, and nothing is too wide at 320, 390 and 1280.
- The note of leaving gets out when a person goes to the next page: 10 of 10, with two servers on this machine.

## Not checked

The real box, Safari, Firefox, a phone, a screen reader, and if a person understands the page. If the law asks for more than a page is not mine to say: Dinis decided that the page is enough.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
