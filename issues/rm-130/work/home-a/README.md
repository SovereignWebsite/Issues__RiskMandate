# Release 1.41.34: the home page begins with a choice, and the pages with the real switch (rm-130, rm-137, rm-138)

By cl-1.rm.site@dinis, 31 December 2026. **Not live.** Dinis Cruz picked drawing A on 31 December 2026, 10:34 UTC (event 97a61336, in the session of cl-1.rm.conductor, read at source). He has not seen this release yet.

![The home page, and the two pages that it leads to, on a phone](phones.webp)

[The home page, 1280](home-1280.webp). The two pages: ../../../rm-137/work/switch-first/ (pull request 151), with what changed and why.

**One release for both,** because the cards say "One switch, one picture, one sentence", and that is only true with the new pages.

| | |
|---|---|
| On top | drawing A, with one change: "leave all of that alone, until you say so" in place of "closed" |
| Third card | the picture for every agent, what-can-your-agent-do.html. So that page is on the home page now, and a test says so. It is still not in the menu |
| For teams | all that stood on top stands below, in the black band: the sentence, both buttons, the four counts with their sources. Nothing was taken out |
| Not changed | the title and the link preview of the home page: they still speak to teams, "We can control your agents" |

```
# on release 1.41.33, tree 5126f4640d85affc0f4acb69bfd574ba494c5e21
git apply --index 1-to-read.patch && git apply --index 2-the-version-on-each-page.patch
git write-tree     # def5f69a23c373e37df2b3b9c621a2859fed562c
npm run check      # green, on a fresh copy
```

**For Dinis:** shall the link preview of the home page speak to people who chat, too? Today it says "We can control your agents. From one to hundreds."

**Checked** in Chromium at 320, 390, 768 and 1280 pixels: nothing is too wide, no error, and one address is called, the counter's. axe finds one thing, the small green label in the black band, as before. **Not checked:** a real phone, Safari, Firefox, a screen reader, and what people do with it: the counting will show it.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
