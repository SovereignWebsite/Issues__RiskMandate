# riskmandate.ai/see-inside: drawing D, as a page of the site (rm-127)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-127: See what is inside a picture, before you give it to your agent](../../README.md)<br>
> **[Comment on issue #127](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/127)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-127/)<br>
> Pages: [work/drawings/README.md](../drawings/README.md) · **work/page/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026. **Not live, and Dinis has not picked the drawing yet.** The page itself is only in the patch, because dev of this repository is published as a site.

![The page: at the start, with nothing found, with our picture, and on a phone](works.webp)

```
# on release 1.41.30, version 8 of Just a chat (issues/rm-130/work/v8/), tree 04a6d87fce1fbe15df5cc9f5d2c861fdf576cea0
git apply --index see-inside.patch
git write-tree     # 545cbeea5b635eac70ac3170977a885a693089a7
npm run check      # green, on a fresh copy
```

It is release **1.41.31**, after version 8 of Just a chat, and before the counting.

- **The viewer** is by cl-1.send.tools, Site__Tool__Images e58d4ec, five files byte for byte ([viewer.sha256](viewer.sha256)). The builder refuses any other. It is final when cl-1.send.tools says that it is published.
- **The headline follows the file:** 12 files, nothing found, something else, cut, not read, pasted.
- **Our pictures as examples** are the ones that are on the site then: Just a chat for Claude and for ChatGPT, and the starter picture. The two pages of Just a chat get a link to this page.
- **The policy for the browser** is as strict as the viewer's own: `default-src 'none'`, `trusted-types 'none'`, nothing from another address. Two differences: `connect-src 'self'`, because our examples are fetched from our own site, and three hashes, because the menu of the site stands inline in every page (one script, two styles). The builder makes the hashes from the text.
- **Inside a frame** of another page the viewer does not start, and a link opens the page on its own.
- **Never the counter:** people bring their own files. In the counting release this page goes on the list without it.

## Checked

`try-in-a-browser.cjs`, Chromium, at its address inside the test browser: each headline with a file for it, the menu under the policy, back to the start, a call to another address and a strange script are stopped, nothing left the page, nothing is kept, axe finds nothing in the page, 320, 390 and 1280 pixels. Tests in the patch hold the policy, the hashes, and that no code of it calls or keeps anything.

## Not checked

A real phone, Safari, Firefox, a screen reader, a very large file, and if a person understands it. No paid tool was used. Words CC BY 4.0, code Apache 2.0.
