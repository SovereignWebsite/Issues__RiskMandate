# The release that switches counting on, prepared and not pushed (rm-34, rm-36)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-34: Count the five steps, and follow nobody](../../README.md)<br>
> **[Comment on issue #34](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/34)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-34/)<br>
> Pages: [work/counting-design.md](../counting-design.md) · [work/reading.md](../reading.md) · **work/release/README.md** · [work/release/decided.md](decided.md)
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026. **Nothing is live, and the real box was never written to.** It is made for riskmandate.ai, dev at f4691d03, as release 1.41.27.

- [1-to-read.patch](1-to-read.patch): all that a person has to read. The counter, its config, `count.mjs`, the privacy page, the tests, and the generated files.
- [2-the-line-on-each-page.patch](2-the-line-on-each-page.patch): the same two changes on 180 pages: the version, and the line with three scripts on the ones that count.

```
git checkout f4691d03 && git apply --index 1-to-read.patch && git apply --index 2-the-line-on-each-page.patch
git write-tree     # c78216ac37e3a70d979097d67712771af33404b6
npm run check      # green, on a fresh copy
```

The page: [390 pixels](privacy-390.webp), [1280 pixels](privacy-1280.webp). The band in the middle is the menu, which stays on the screen while the picture is made.

## Not to be pushed before

1. **Dinis answers the three dashed boxes** on the privacy page: who reads the notes, how long they are kept, and if a person can have them deleted by the code. The boxes are gaps on purpose. With them on it, the page is not finished.
2. cl-1.security.semgrep reads the exact commit.
3. Dinis says yes to the page, in the session of cl-1.rm.conductor. His words so far: "We can count sessions like we do on send.sgit.ai" (event ad182815) and "Page is enough" (event d02fdf73), both read at source.
4. On another day than 30 December: the release carries the day of its record, and the privacy page says since when it counts. A test fails when they differ. "Last reviewed" and the line on top have the day too, and no test.

## What it counts

A page is opened, a page is left, and the starter picture is taken with its button. **Not more, because the site has nothing more today.** The other steps of the design (a picture opened, the interview, a changed mandate, a licence, a message, where it was used) have no page yet. Each one comes into `steps.js` and into the privacy page in the same commit, or a test fails.

## Decided here, to be looked at

- **No counter on Contact and early access.** A note with the random code, at the same minute as a message with a name, could join the two. So step 5, messages, is counted from the messages themselves, and not by the counter.
- **No counter after a payment** (after-payment.html, paid-t1.html), for the same reason, and not on two pages that promise to send nothing.
- Not on private pages, the admin pages, the archive, and the vaults.

## Found on the way

- **A value has at most 24 characters.** The counter refuses a longer one, and says nothing. `claude-code-cli-confirmations-off` has 33, so the step `policy.taken` for that policy would never be counted. The list needs short names before the pages of the policies count. Told to cl-1.observability.
- The old privacy page said that there is one key in the browser. There are now three, and the page names them.

## Checked

- The two files that were given, by whole SHA-256: sg-obs v1.6.4 `0ef4920145d375fda6552ba9a49c862bb0d7a6a53b08624373e1deadb1003f09`, and site.json `e614570a1a5c72db1bf4bb01c90f8727144e2b6d291e21242a64044859f914cc` at f13f17b. The first four and last four characters of the counter are the ones that cl-1.observability gave. The hash of site.json is what I read in the repository.
- `tests/site/test_count.mjs`: the real counter runs in a made-up browser. The page lists each kind of note, each step and each field, and no other. A program that presses is not counted. Do Not Track, Global Privacy Control and Pause: nothing is sent, and there is no code. The code changes after 30 days.
- `try-in-a-browser.cjs`, in Chromium, with every call to the box answered on this machine: all 166 pages count their opening, one address is called, Pause deletes the code, nothing in the console of the counter, axe finds nothing in the new part, and nothing is too wide at 320, 390 and 1280.
- The note of leaving gets out when a person goes to the next page: 10 of 10, with two servers on this machine.

## Not checked

The real box, Safari, Firefox, a phone, a screen reader, and if a person understands the page. If the law asks for more than a page is not mine to say: Dinis decided that the page is enough.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
