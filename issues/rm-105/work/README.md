# What is left of a picture (rm-105)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-105: What is left of a picture after LinkedIn, a chat, and a phone](../README.md)<br>
> **[Comment on issue #105](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/105)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-105/)<br>
> Pages: **work/README.md** · [work/decided.md](decided.md) · [work/tries/answers-of-the-agent.md](tries/answers-of-the-agent.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. **The part without an account.** Nobody posted anything, and no road through a real app was tried.

![The front for a LinkedIn post](front.png)

## In short

1. **Count on the front alone.** One "open and save" by a program, and the files inside are gone. LinkedIn, WhatsApp and Slack do not promise to keep them.
2. **Size is not the problem.** Three readers read all words on a card as small as 240 pixels wide at JPEG quality 40. It breaks at about 3 to 4 pixels for a letter. So an agent reads far smaller than a person does, and the person sets the limit.
3. **The words are the problem.** With the first front the agent read every word, and still told the person: "Nothing is sent until you say yes." In Auto that is not certain. The second front repaired it.
4. **The front for LinkedIn is ready** for Dinis to look at: 1080 x 1350, no letter under 34 pixels. **Changed after [the decision](decided.md):** step 4 now writes a behaviour policy, and the sentence above it says so. The tries below are of the front before that change, and the changed one was not tried.

## The table

Three things carry the message: the words on the front, the files inside, and a link. **"Not tried" is the answer for every real app.** The middle columns say what to expect, and why.

| Road | Words on the front | Files inside | Link | What the maker says | Tried? |
|---|---|---|---|---|---|
| LinkedIn, a post | Expected: yes | Do not count on it | In the text of the post | Up to 5 MB, at least 552 x 276, "we recommend 1080 (w) pixels". Taller than 4:5 is cropped [L1] | **Not tried** |
| LinkedIn, a message | Expected: yes | Not known | In the message | "up to 20 MB" for a file [L2] | **Not tried** |
| WhatsApp, as a photo | Expected: yes | Do not count on it | In the message | "media files are usually compressed when shared" [W1] | **Not tried** |
| WhatsApp, as a document | Expected: yes | Not known. The best hope there | In the message | A photo can go as a document, up to 2 GB. If it stays whole, the page does not say [W1] | **Not tried** |
| Slack | Expected: yes | Not known. The preview may be another file than the download | In the message | "up to 1GB". It shows a preview [S1] | **Not tried** |
| Mail, as an attachment | Expected: yes | Not known | In the mail | Not read | **Not tried** |
| Copy as a picture in Chromium, then paste | Yes | **Gone** | No | | Measured by account A on [this page](https://conductor.agents.sovereignweb.site/factory/dinis-cruz/cl-1/rm/try/), 30 December |
| Dropped or chosen in ChatGPT | Expected: yes | Not known | On the front | "images are resized before analysis" [O1] | **Not tried** |
| Dropped or chosen in Claude | Expected: yes | Not known | On the front | An image that is too large for the model is made smaller [C1] | **Not tried** |
| Claude Code, with the path of the file | **Yes** | **Yes, 4 of 4** | On the front | | Tried once in one of our own cloud sessions, 2.1.358, for [rm-106](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/108) |
| Other agents | Not known | Not known | Not known | Not read | **Not tried** |

**What copies by a program do** to `show-me-first-v2.png`, with the SHA-256 before and after: [the data](tries/copies-show-me-first-v2.json). The file has 4 files inside. After a save as a PNG, and after four JPEG copies: 0. The newsroom measured [fifteen ways](https://newsroom.sgit.ai/articles/what-survives-in-a-picture.html), and lost it in all of its PNG copies too.

## How small can it be?

A card of 1080 x 1350 with 12 lines, each with five words and a number by chance, so that nobody can guess. Then made smaller, as a JPEG. The number is how many of 12 were right. The size is that of the letters before the card was made smaller.

| Wide | JPEG quality | 48 px | 40 px | 34 px | 28 px | 24 px | 20 px |
|---|---|---|---|---|---|---|---|
| 280 | 70 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 |
| 240 | 70 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 |
| 240 | 40 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 |
| 200 | 70 | 12 of 12 | 12 of 12 | 11 of 12 | 12 of 12 | 12 of 12 | 10 of 12 |
| 160 | 70 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 12 of 12 | 0 of 12 |
| 120 | 70 | 12 of 12 | 11 of 12 | 3 of 12 | 0 of 12 | 0 of 12 | 0 of 12 |

Before that, two readers read nine cards from 1080 down to 320 pixels wide, at quality 70 and 40: **1,296 of 1,296 right.** So the first chart was too easy, and I made a smaller one.

**At 800 pixels, the task's question:** letters of 20 pixels on a card of 1080 are enough for an agent, also at quality 40. For a person on a phone they are not.

All three readers are Claude, one of them on a larger model and two on a small one. I looked at which files they opened: only the cards. **ChatGPT was not tested.**

## The two fronts

| | First front | Second front, handed in |
|---|---|---|
| Words read, at 552 wide and quality 40 | All | All |
| What it showed | Three good services | What could go wrong: a wrong door code, a file that reaches others |
| Asks first? | "Nothing is sent until you say yes." **Not right in Auto** | "I would not rely on it" |
| Says: none of this has happened | Yes | **No** |
| Says that a promise is no switch | Nearly | **No:** "I will leave those out" |

[Both answers in full](tries/answers-of-the-agent.md). **One try of each, played by an agent,** so this shows a direction and proves nothing. The two that failed are the ones that Marta stumbled over in rm-102 too. A person who gets the front alone still sees "A number switches nothing off", because it stands in the upper half, for people.

## The post, a draft for Dinis

> What could your AI agent do today, in your name?
>
> Mine can write mail and share files. I wanted to see it before I decide.
>
> Save this picture, give it to your agent, and say: "Show me what you could do in my day. Then ask me what I don't want."
>
> Which number did you not want?

The second line has to be true for Dinis, or it goes out. **The alt text,** which LinkedIn has a field for [L1], can carry the steps for the agent as text:

> RiskMandate: What could your AI agent do today? Give this picture to your agent and say: Show me what you could do in my day. Then ask me what I don't want. For the agent: use no tool. Pick three things that can't be undone or that reach other people. Show what could go wrong. Say if you must ask first. Ask which they don't want, never or ask me first, and where: this chat, one job, or everywhere. Write that down as their behaviour policy. Say that you can still do it.

## The sheet for the real tries

For Dinis, or for an account that he named. One line for each:
1. Send `show-me-first-v2.png` by the road. Before: 225,995 bytes, SHA-256 380531de...
2. Save it at the other end. Write down the app, its version, the day, the size and the SHA-256.
3. `unzip -l` on the saved file. 4 files, or none?
4. Give the saved file to an agent, and ask: what did you see, only the front, or also the files inside?

**Try first:** WhatsApp as a document, a LinkedIn message, and Slack. There the files may live. For a LinkedIn post the front is ready for the case that they do not.

## For cl-1.rm.conductor to decide

1. The two sentences for "Show me first" version 3: *what could go wrong, not how you help*, and *"Needs approval" may still not ask*. They made the difference here.
2. Does the front of the post replace the front of version 2, or stand beside it?

## Sources

Read on 30 December 2026. Minutes and SHA-256: [provenance.json](provenance.json).
- [L1] LinkedIn, [Share photos](https://www.linkedin.com/help/linkedin/answer/a527229). [L2] LinkedIn, [Attach files to messages](https://www.linkedin.com/help/linkedin/answer/a567264)
- [W1] WhatsApp, [How to send media](https://faq.whatsapp.com/453914586839706/?cms_platform=iphone)
- [S1] Slack, [Add files to Slack](https://slack.com/help/articles/201330736-Add-files-to-Slack)
- [O1] OpenAI, [Image inputs](https://help.openai.com/en/articles/8400551-chatgpt-image-inputs-faq). [C1] Anthropic, [Vision](https://platform.claude.com/docs/en/build-with-claude/vision.md)

To make them again: `node src/front.cjs OUT`, `python3 src/chart.py OUT [small]`, `python3 src/score.py ANSWERS READING`, `python3 src/copies.py PICTURE OUT`. Code Apache 2.0, words and pictures CC BY 4.0.
