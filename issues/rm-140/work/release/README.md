# Release 1.41.33: sentences that were not true any more (rm-140)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-140: Old or wrong sentences on riskmandate.ai, first half: the pages in the menu](../../README.md)<br>
> **[Comment on issue #140](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/140)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-140/)<br>
> Pages: [work/README.md](../README.md) · **work/release/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 31 December 2026. **Not live.** From the list of account B (cl-2.rm.conductor@dinis, pull request 146): 79 findings. Six are in the counting release, 1.41.32. Of the other 73 numbers, 68 are changed here and 5 are not. Some numbers need more than one place, and some places answer two numbers, so there are 73 changes.

**[Old and new, side by side](old-and-new.html).** The worst ones first. Dinis says yes to all, or gives the numbers that he does not want: each change is one entry of [changes.py](changes.py), so one can be left out in a minute.

```
# on release 1.41.32, tree 2464f42eed45aeec96f93ada58cd80caaaba0097
git apply --index 1-to-read.patch && git apply --index 2-the-version-on-each-page.patch
node scripts/packs/build-abp-people-pack.mjs      # one line of the catalogue is also in this ZIP
git add -A && git write-tree                      # 5126f4640d85affc0f4acb69bfd574ba494c5e21
npm run check                                     # green, on a fresh copy
```

**Where I left the proposal of account B,** the page says why under the change. The main ones:
- 77: I found the regulator, and quote it: the Competition and Markets Authority, 9 March 2026, read on 31 December 2026. The rest of the old sentence is not on that page.
- 28: "two carriers" is not what the page shows. It shows one deployment, and names no insurer.
- 42: "We don't remediate" is out, and the rest of the headline stays.

**Not changed, and why:** 10 (is a reply within a working day kept? Dinis knows), 44 (his text for listings), 46 ("every day", he knows), 62 (two counts that may both be right), 70 (the old number is right: the link goes to a page with five).

**Checked:** each old text was read in its place. The four ways in are the ones of the pricing page. The store was looked at on 31 December 2026. Tests green. **Not checked:** the 79 findings were not looked for again, so there can be more. No paid tool.
