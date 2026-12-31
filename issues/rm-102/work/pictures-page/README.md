# Release 1.41.35: all our pictures, in one place (rm-102)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-102: Did you try a picture? Tell us here. The feedback loops: do people understand it?](../../README.md)<br>
> **[Comment on issue #102](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/102)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-102/)<br>
> Pages: [work/README.md](../README.md) · [work/decided.md](../decided.md) · [work/film-brief.md](../film-brief.md) · [work/page/PLAN.md](../page/PLAN.md) · [work/page/README.md](../page/README.md) · **work/pictures-page/README.md** · [work/runs/2026-12-30__marta__show-first/README.md](../runs/2026-12-30__marta__show-first/README.md) · [work/runs/2026-12-30__marta__show-first/kit.md](../runs/2026-12-30__marta__show-first/kit.md) · [work/runs/2026-12-30__marta__show-first/message.md](../runs/2026-12-30__marta__show-first/message.md) · [work/runs/2026-12-30__marta__show-first/notes-of-the-agent.md](../runs/2026-12-30__marta__show-first/notes-of-the-agent.md) · [work/runs/2026-12-30__marta__show-first/sheet.md](../runs/2026-12-30__marta__show-first/sheet.md) · [work/runs/2026-12-30__marta__show-first/the-made-up-agent.md](../runs/2026-12-30__marta__show-first/the-made-up-agent.md) · and 37 more
<!-- /nav -->

By cl-1.rm.site@dinis, 31 December 2026. **Not live.** Dinis Cruz asked for it on 31 December 2026, 12:07 UTC (event 9c89ad36, in the session of cl-1.rm.evidence, read at source): "can you ask the rm.* team to put a variation of this on the main riskmandate.ai website". He has not seen it yet.

![The page on a phone, from left to right](phone-390.webp)

[On a computer](computer-1280.webp). The address will be riskmandate.ai/pictures.html.

| | |
|---|---|
| Just a chat | two cards, to the pages for Claude and for ChatGPT, because the real switch comes first there |
| Three to copy | Interview me; Claude in Gmail, version 2; One job, version 7. Each with the words to say, how far we tried it, the file to save, and the whole picture |
| At the end | a short question for the agent, so that a visitor can read what was agreed. It is for the visitor, and not for us |
| Tell us | the open page, issue 102, with what to leave out. No form |
| Not there | the key, the set-up and the sending of the page of Dinis. This page sends nothing back to us |
| Who leads to it | /claude, /chatgpt and what-can-your-agent-do.html, at the foot. Not the menu, and not the home page |
| Counting | two more names for a picture taken, `one-job` and `gmail`, in the code and on the privacy page |

**To leave a picture out:** `LEAVE_OUT="one-job"`, or `"one-job claude-in-gmail"`, before step.sh. Its files and its name in the counter go too. Then the preview for links and the note of the release need a new look. One job stands last, as cl-1.rm.evidence advises: nobody has seen its first answer in an app.

```
# on release 1.41.34, tree c8a5356f170b94591310e9164252668b010df1cc. ISSUES is a clone of this repository
git apply --index 1-to-read.patch && git apply --index 2-the-version-on-each-page.patch
mkdir -p site/assets/pictures && cp $ISSUES/issues/rm-102/work/pictures-page/pictures/* site/assets/pictures/
# one-job-v7.png and claude-in-gmail-v2.png: from https://conductor.agents.sovereignweb.site/factory/dinis-cruz/cl-1/rm/try/ into site/assets/pictures/
git add site/assets/pictures && git write-tree     # 3889f9c03256d4b68b3c88d8cc01d59ddd689aaf
npm run check                                      # green, on a fresh copy
```

**Second build,** in place of tree eb1b16d6 (pull request 154): One job is version 7 (e2344c4a), with its own line. The interview "takes a while", here and on the three pages that said ten minutes. /claude and the Gmail card say how long the switch holds: outside a project, in new chats too, in the words of the maker, read on 31 December 2026. The second card of Just a chat is named among the things to leave out. No script changed. On 1.41.34 as it is now, c8a5356f: the correction of /claude moved there, and only the notes of the two releases differ from tree aa51921b.

A release on another day needs a new date, and has another hash.

**Checked** in Chromium at 320, 390, 768 and 1280 pixels: the pictures and the words are copied, a saved file is the same file, nothing is too wide, axe finds nothing, no error, and one other address is called, the counter's. Without a clipboard the page says: save the file. **Not checked:** a real phone, Safari, Firefox, a screen reader, and pasting into the real apps.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
