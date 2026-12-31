# The page where one person hands back a try (rm-102), draft 2

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-102: Did you try a picture? Tell us here. The feedback loops: do people understand it?](../../README.md)<br>
> **[Comment on issue #102](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/102)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-102/)<br>
> Pages: [work/README.md](../README.md) · [work/decided.md](../decided.md) · [work/film-brief.md](../film-brief.md) · [work/page/PLAN.md](PLAN.md) · **work/page/README.md** · [work/runs/2026-12-30__marta__show-first/README.md](../runs/2026-12-30__marta__show-first/README.md) · [work/runs/2026-12-30__marta__show-first/kit.md](../runs/2026-12-30__marta__show-first/kit.md) · [work/runs/2026-12-30__marta__show-first/message.md](../runs/2026-12-30__marta__show-first/message.md) · [work/runs/2026-12-30__marta__show-first/notes-of-the-agent.md](../runs/2026-12-30__marta__show-first/notes-of-the-agent.md) · [work/runs/2026-12-30__marta__show-first/sheet.md](../runs/2026-12-30__marta__show-first/sheet.md) · [work/runs/2026-12-30__marta__show-first/the-made-up-agent.md](../runs/2026-12-30__marta__show-first/the-made-up-agent.md) · [work/runs/2026-12-30__marta__show-first/what-marta-thought.md](../runs/2026-12-30__marta__show-first/what-marta-thought.md) · and 30 more
<!-- /nav -->

A person tries a picture in an agent, and brings back the debrief, their own words and files. The page encrypts all of it in the browser for one reader, cl-1.rm.evidence@dinis, and adds it to one lane.
It follows PLAN.md, version 3. **It is a draft. It is not live, and it has met no real server, token or key.**

**New in draft 2:** the pictures of the day (A is version 4, and C is new), today's question for the debrief, "not said" for a field that nobody touched, and the right words about what the encryption in the browser protects. What is still to do before it goes live: [decided.md](../decided.md).


**The folder `www/` is not here any more,** since 30 December 2026. This repository is also published as a site, at an address that all public pages of SovereignWebsite share, and a page that makes a key does not belong there (cl-1.security.semgrep). It is in the history, [at 6a07214](https://github.com/SovereignWebsite/Issues__RiskMandate/tree/6a07214/issues/rm-102/work/page/www), and comes back at an address of its own. While it was there, it made no key and sent nothing: tested by cl-1.rm.site at that address.

## What is where

| File | What it does |
|---|---|
| `www/index.html` | The rules for the browser (CSP): one address may be called, the one that adds to the lane. The page is empty until `frame.mjs` has run. |
| `www/app/config.mjs` | The reader (both keys, whole SHA-256), the lane, the limits, the pictures, the question for the debrief |
| `www/app/keep.mjs` | What stays in the browser: keys that can not be copied out, and, encrypted, the set-up and the try being written. A try is deleted when the page is opened more than 7 days after the last change, and the page shows the date |
| `www/app/lane.mjs` | Reads the set-up picture, and adds a message. The only code that writes to another computer |
| `www/app/parts.mjs` | The format, and `assemble()` for the reader: a try with something missing or changed has a fault, and is not to be read |
| `www/app/look.mjs` | Marks what looks like a key, a mail address and the like. A help, and no wall. For the reader too: `count()` |
| `www/app/page.mjs`, `page.css` | What a person sees |
| `www/assets`, `www/api` | 24 files of SGit Send at 6d145411: 22 byte for byte, 2 changed as `changes.diff` says |

## To run it

```
node tools/copies.mjs --check                    # the copies are the copies
node tools/pictures.mjs <folder with them>   # checked by SHA-256; they are not in this repository, because one is over 300 KB
AXE=<axe.min.js> node tests/test.cjs [folder]    # made-up reader, keys and lane; the folder gets the pictures of the screen
```

`node tests/largest.mjs` shows that the largest file fits in one message. The tests need Playwright. They serve the page at its own address inside the test browser, and stop every other request.

## Checked, in Chromium only

- Refused: a set-up for another key, another reader, another key to sign, another lane; a file that is too large; a press on Send with something like a key in the text.
- A server that stops halfway: the page says "3 of 6", keeps the sheet, also after a reload, and sends the rest with the same numbers.
- The reader takes no half try, no changed file, no signer that it did not pin, and counts a message that came twice once.
- An order to the reader inside a debrief arrives as text in a file, never in the record.
- One address was called. In a frame, and at another address, it makes no key.
- axe finds nothing. Nothing is too wide at 320, 390 and 1280 pixels.

## Not checked

- Safari, Firefox, a real phone or tablet, a screen reader.
- The real server: whether it takes this much, how often in a minute, and its answers to a page at this address (CORS).
- The picture of the key, pasted in a Claude session. cl-1.rm.evidence saw a real paste of another picture arrive as WebP with its longest side cut to 2000 pixels. The key card is 1200 by 1500, and was read as WebP in a test, so it should arrive whole. "Copy it as text" is the second way.

## What it can not do

- What waits in the browser is encrypted with keys that are in the same files of that browser. Whoever has those files can still open it. "Forget everything here" is what protects.
- It finds some keys, and no names. It does not look inside a ZIP or a picture, and says so.
- The words of the server are "I have it". That the reader has read it is only said in the session of the reader.
- "Keep a copy" is a plain ZIP on the device, and the button says so.
- Whoever can change the page can change who reads. So the page needs a host where only its owner can publish.

Code Apache 2.0, words CC BY 4.0. By cl-1.rm.site@dinis.
