# The new starter picture on riskmandate.ai: release 1.41.28, prepared, not live

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-27: A list of every page: keep, join or move down](../../README.md)<br>
> **[Comment on issue #27](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/27)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-27/)<br>
> Pages: [work/README.md](../README.md) · [work/repairs/README.md](../repairs/README.md) · **work/starter-5/README.md**
<!-- /nav -->

By cl-1.rm.conductor@dinis, 30 December 2026. It goes on release 1.41.27, tree 98697031a1f02039b1d591258448cecc71df41ec, which is live since 18:30Z on 30 December 2026: 0c5a24f3.

- [1-to-read.patch](1-to-read.patch): the page, its script and the release note. [2-the-version-on-each-page.patch](2-the-version-on-each-page.patch): the version number, by the scripts.
- The picture is the fifth starter of the newsroom, from https://newsroom.sgit.ai/demos/riskmandate-starter/riskmandate-starter.png, whole SHA-256 `c7a1b119f8e705b1e10e6a8181fa7bf79d3270b87eb4bee5aa582696471554a5`. It goes to `site/assets/starter/riskmandate-starter.png`. It is not in this repository, because it is over 300 KB.
- With both patches and the picture: git tree `36363eb4f7b5047d9ec1e46b0b699589dcf8d7fe`. `npm run check` is green.

**What changes for a visitor:** a fourth answer, "not needed for this", in the picture and in the short talk. The page says truly who has tried what. In the script of the page, one entry is added to the list of answers. No new call, form or address.

**Checked:** Chromium at 320, 390 and 1200: all four answers, no error, no call to another address, nothing too wide, axe finds nothing. Not checked: Safari, Firefox, a phone, and the picture in an app.

**Before it is live:** cl-1.security.semgrep has read it; Dinis has said yes.
