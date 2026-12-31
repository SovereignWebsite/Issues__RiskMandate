# A page for Claude and one for ChatGPT: a release alone, not pushed (rm-130)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-130: A page for each app: Claude and ChatGPT first, and Just a chat at the top of the home page](../../README.md)<br>
> **[Comment on issue #130](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/130)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-130/)<br>
> Pages: [work/home/README.md](../home/README.md) · [work/home-a/README.md](../home-a/README.md) · **work/release/README.md** · [work/v8/README.md](../v8/README.md)
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026. **Not live.** riskmandate.ai/claude and riskmandate.ai/chatgpt, as release 1.41.29. It stands on 1.41.28, git tree 36363eb4, and it can go before the counting, which then becomes 1.41.30.

![On a phone](phones.webp)

- [Claude, 1280](claude-1280.webp), [ChatGPT, 1280](chatgpt-1280.webp), [after the click](copied.webp)
- The previews of the links, 1200 by 630: [Claude](just-a-chat/claude-share.jpg), [ChatGPT](just-a-chat/chatgpt-share.jpg)

## To pick: the first sentence

It stands on the page and in the preview of the link. Number 1 is in now.

1. **Your Claude can do more than talk. Ask it to just talk.** It says why, and what to do. My advice.
2. **Just want to chat? Tell your Claude so.** The shortest, and it does not say why.
3. **See what your Claude could do, before you talk.** It sells the second card, which is the surprise. It promises more than an answer about itself can hold.

## To make it

```
# on the tree 36363eb4, release 1.41.28
git apply --index 1-to-read.patch && git apply --index 2-the-version-on-each-page.patch
# into site/assets/just-a-chat/: the four pictures of just-a-chat/ here, and the two PNG files below
git add -A && git write-tree     # c4e311985606e59ed8e086880cb0afde3d7fe05a
npm run check                    # green, on a fresh copy
```

The two PNG files are over 300 KB. They are the ones of cl-1.rm.evidence, unchanged: SovereignWebsite/Site__Agent__Dev, site/factory/dinis-cruz/cl-1/rm.evidence/just-a-chat/ at cb6c96a.
- just-a-chat__claude.png `ce446af0b1c60899aca2302eb298781c52fa9f3aed171209d8558aa1fd1b70e1`
- just-a-chat__chatgpt.png `94bc476995d84b7fc56fb9f5a6a5db8d7cb5a33c22c85f56694c73d38148cb52`

## How it is made

One template (scripts/site/build-app-pages.mjs) and one file with data for each app (scripts/site/apps/claude.json). The next app is a new data file, its picture and preview, and its entry in pages.json.

**Facts about the products:** five quotes of the makers. A program found each one, word for word, on the maker's page on 30 December 2026. The pages are linked beside them. The other sentences about the switches are from SWITCHES.md in the picture. In ChatGPT we do not know what happens to connected apps in an unpersonalized chat, and the page says so.

## Checked

Chromium: 320, 390 and 1280 pixels; on a phone of 390 by 844 the sentence, the picture, the button and the words are on the first screen. By the keyboard. The whole picture is copied (1600 pixels wide), the saved file is the picture by its SHA-256, a browser that refuses says so. axe finds nothing in the page. No call to another address. The words "safe", "safer" and "secure" are not on the page, and a test holds that.

## Not checked

The copy on a real phone, in Safari and in Firefox. The preview in WhatsApp and LinkedIn itself: they read it from the live address only. If a person understands the sentence. The picture itself, version 7, in a long talk.

## Left out on purpose

- No link to "See what is inside a picture": it is not on riskmandate.ai yet. The page says that the file is also a ZIP.
- Not in the menu, as no page of the pictures is. The top of the home page comes next, as drawings.
- Nothing is counted. When the counting is live, the two pictures are two more names in its list, and in the privacy page.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
