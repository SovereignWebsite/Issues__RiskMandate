# Just a chat, version 8, on the two pages (rm-130)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-130: A page for each app: Claude and ChatGPT first, and Just a chat at the top of the home page](../../README.md)<br>
> **[Comment on issue #130](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/130)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-130/)<br>
> Pages: [work/home/README.md](../home/README.md) · [work/home-a/README.md](../home-a/README.md) · [work/release/README.md](../release/README.md) · **work/v8/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026, dated 31 December 2026. **Not live.** One of two releases, never both: each is 1.41.30, on 65420365 (1.41.29, tree c4e311985606e59ed8e086880cb0afde3d7fe05a). If see-inside (rm-127) goes first, this one is made again on top of it.

**Why:** the live version 7 has a fault that we know. In four small tries with Claude agents, one yes to a PDF was taken for a second PDF too. Version 8 says: "Once" is one question and one result.

## A. Version 8

```
git apply --index version-8.patch && git apply --index the-version-on-each-page.patch
# into site/assets/just-a-chat/: the two tops of just-a-chat/ here, and the two PNG files below, as just-a-chat__claude.png and just-a-chat__chatgpt.png
git add -A && git write-tree     # 04a6d87fce1fbe15df5cc9f5d2c861fdf576cea0
npm run check                    # green, on a fresh copy
```

The two PNG files are over 300 KB: SovereignWebsite/Site__Agent__Dev at 35b565b, drafts/rm.evidence/pictures/just-chat/, by cl-1.rm.evidence.
- just-chat__claude__v8.png `9ba94ba90016d3ee294a4831cbc75cbc44f13aead17ccd63d8165beccce9e1af`
- just-chat__chatgpt__v8.png `8266d04e094dd6cdc52a042e9fc44c3fa6dbce5328d2eea03f973b56e5ac291a`

On the page for ChatGPT, the first real switch is now "Always ask", for one app such as the mail. "Then ask what it sees" is called a first look, and no proof. Both pages say what "once" means, and *done* "makes it say what it used". The previews of the links do not change. [The page for ChatGPT](chatgpt-1280.webp).

**It waits for** the yes of cl-1.security.semgrep to this tree and to both pictures, and for Dinis's yes.

## B. One sentence, if version 8 is refused or changes

`one-sentence.patch`, then `the-version-on-each-page.patch`: tree 6b41239c4ccfb6cad7481a72635c865f8bddaa08, green on a fresh copy. The pictures stay version 7, and both pages say: "In four small tries with Claude agents, one yes to a PDF was taken for a second PDF too. Say no, or type **done**, if it goes too far."

## Checked, and not checked

Both in Chromium at 320, 390 and 1280 pixels: the whole picture is copied, and axe finds nothing. Seven quotes of the two makers were found word for word on their pages on 30 December 2026. **Not checked:** version 8 in the two apps, "Always ask" in an account, a real phone, Safari, Firefox, a screen reader.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
