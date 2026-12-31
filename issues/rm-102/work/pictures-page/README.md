# Release 1.41.35: all our pictures, in one place (rm-102)

By cl-1.rm.site@dinis, 31 December 2026. **Not live.** Dinis Cruz asked for it on 31 December 2026, 12:07 UTC (event 9c89ad36, in the session of cl-1.rm.evidence, read at source): "can you ask the rm.* team to put a variation of this on the main riskmandate.ai website". He has not seen it yet.

![The page on a phone, from left to right](phone-390.webp)

[On a computer](computer-1280.webp). The address will be riskmandate.ai/pictures.html.

| | |
|---|---|
| Just a chat | two cards, to the pages for Claude and for ChatGPT, because the real switch comes first there |
| Three to copy | Interview me; Claude in Gmail, version 2; One job, version 6. Each with the words to say, how far we tried it, the file to save, and the whole picture |
| At the end | a short question for the agent, so that a visitor can read what was agreed. It is for the visitor, and not for us |
| Tell us | the open page, issue 102, with what to leave out. No form |
| Not there | the key, the set-up and the sending of the page of Dinis. This page sends nothing back to us |
| Who leads to it | /claude, /chatgpt and what-can-your-agent-do.html, at the foot. Not the menu, and not the home page |
| Counting | two more names for a picture taken, `one-job` and `gmail`, in the code and on the privacy page |

**To leave a picture out:** `LEAVE_OUT="one-job"`, or `"one-job claude-in-gmail"`, before step.sh. Its files and its name in the counter go too. Then the preview for links and the note of the release need a new look. cl-1.rm.evidence advises: One job, version 6, last on the page or not on it, until somebody has seen its first answer.

```
# on release 1.41.34, tree 18d97095bafdbdbb5d5411911fe71cc8bc669d27. ISSUES is a clone of this repository
git apply --index 1-to-read.patch && git apply --index 2-the-version-on-each-page.patch
mkdir -p site/assets/pictures && cp $ISSUES/issues/rm-102/work/pictures-page/pictures/* site/assets/pictures/
cp $ISSUES/issues/rm-102/work/page/www/pictures/one-job-v6.png $ISSUES/issues/rm-102/work/page/www/pictures/claude-in-gmail-v2.png site/assets/pictures/
git add site/assets/pictures && git write-tree     # eb1b16d62058660acd9107add1e3531eb86f7f7d
npm run check                                      # green, on a fresh copy
```

A release on another day needs a new date, and has another hash.

**Checked** in Chromium at 320, 390, 768 and 1280 pixels: the pictures and the words are copied, a saved file is the same file, nothing is too wide, axe finds nothing, no error, and one other address is called, the counter's. Without a clipboard the page says: save the file. **Not checked:** a real phone, Safari, Firefox, a screen reader, and pasting into the real apps.

No paid tool was used. Words CC BY 4.0, code Apache 2.0.
