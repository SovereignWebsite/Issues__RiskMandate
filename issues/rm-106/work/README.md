# What each agent can show to a person (rm-106)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-106: What can each agent show to a person?](../README.md)<br>
> **[Comment on issue #106](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/106)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-106/)<br>
> Pages: **work/README.md** · [work/check-d.md](check-d.md) · [work/decided.md](decided.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. From the makers' public pages, read between 15:10 and 15:12 UTC. No account was opened. **I am Claude, and three of the five rows are about Claude.** A reader who is not Claude is wanted.

## In short

1. **ChatGPT and Claude can both show something to click, inside the chat.** So the best "Show me first" there is a page, and not a picture.
2. **A press can be the answer in one place that we know:** in Claude's chat, a click in a visual sends a message to Claude. In Cowork it does not. For ChatGPT the page does not say.
3. **On a phone, Claude's visuals do not show.** An artifact does, and it is a page that stays.
4. **In a terminal: numbered lines, and the answer as a choice.**
5. **Whether ChatGPT or Claude opens the files inside our picture, no page says.** OpenAI writes that images are resized before the model looks. So the words on the front have to be enough, and large. This is for [rm-105](../../rm-105/README.md).

## The rows

| Product | Can it draw? | Can one click? | Files inside our picture? | Best form | If not |
|---|---|---|---|---|---|
| **ChatGPT, Chat** | Yes | Yes | Not known | A page to click | A drawing |
| **ChatGPT, Work** | Yes | Yes | Not known | A page to click | Numbered lines of text |
| **Claude in the browser** | In part | Yes | Not known | A page to click | A drawing |
| **Claude on the desktop** | In part | Yes | Not known | A page to click | A drawing |
| **Claude Code in a terminal** | In part | In part | Likely | Numbered lines of text | A page to click |

As data: [rows.json](src/rows.json). As a graph with an identifier for each product, form and page: [graph.json](graph.json).

### ChatGPT, Chat
Version: GPT-6, not the Pro option.

- **Can it draw?** Yes. "ChatGPT Images lets you create new images and edit existing images in ChatGPT." [[oa-imgs](https://help.openai.com/en/articles/11084440-images-in-chatgpt)].
- **Can it show something that one clicks?** Yes. "Responses can include graphics, tappable buttons, forms, charts, and interactive experiences you can use directly in your conversation." [[oa-ui](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt)].
- **Can it open the files inside our picture?** Not known. "The model doesn't process original file names or metadata, and images are resized before analysis, affecting their original dimensions." [[oa-img](https://help.openai.com/en/articles/8400551-chatgpt-image-inputs-faq)]; "The environment can use files made available to the session" [[oa-data](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt)]. The first is about the model that looks at the picture. If its Python gets the whole file, no page says.
- **Where does it stop?** "The Pro reasoning option uses GPT-6 Astra and does not support Intelligent UI." [[oa-ui](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt)]; "No. Intelligent UI is available in Chat, not in the Work tab." [[oa-ui](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt)]; "State is not retained across chat threads." [[oa-ui](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt)]. A person can ask for less of it in the settings.

### ChatGPT, Work
Version: not given.

- **Can it draw?** Yes. "You can create and edit images on the web and in the desktop, iOS, and Android apps." [[oa-imgs](https://help.openai.com/en/articles/11084440-images-in-chatgpt)].
- **Can it show something that one clicks?** Yes. "ChatGPT Sites lets you create, preview, publish, and share interactive websites and lightweight apps." [[oa-sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites)]. A Site is a page of its own, and not a part of the answer. It is for Plus, Pro, Business and Enterprise.
- **Can it open the files inside our picture?** Not known. No page that we read says it.
- **Where does it stop?** "Building or editing a Site counts toward Codex usage." [[oa-sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites)]; "Describe what you want to build, then review and refine a private preview before publishing." [[oa-sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites)].

### Claude in the browser
Version: not given.

- **Can it draw?** In part. "Claude doesn’t generate photos or illustrations the way image-generation tools do." [[cl-images](https://support.claude.com/en/articles/9002504-can-claude-produce-images)]; "Claude can generate custom diagrams, charts, and interactive visuals directly in your conversation." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]. It draws with the code of a page. No painted scene.
- **Can it show something that one clicks?** Yes. "Once a visual appears, you can interact with it—click buttons, adjust sliders, expand it to full screen—and keep asking follow-up questions." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]; "In chat, clicking inside a visual sends a follow-up prompt to Claude" [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]. So here a press can be the answer.
- **Can it open the files inside our picture?** Not known. "Claude can execute code to create and work with files directly in your conversations." [[cl-create](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)]; "Claude supports the following image formats:" [[cl-up](https://support.claude.com/en/articles/8241126-upload-files-to-claude)]. It has a place to run code. If a picture arrives there whole, no page that we read says.
- **Where does it stop?** "They don’t render on Claude for iOS or Claude for Android." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]; "That shortcut isn't available in Cowork yet, but you can still ask follow-up questions by typing them." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]; "Custom visuals are ephemeral by default." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]. On a phone an artifact is the way: a page that stays.

### Claude on the desktop
Version: not given.

- **Can it draw?** In part. "Custom visuals are currently in beta and available to all Claude users on web and desktop, in both chat and Cowork." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]; "Claude doesn’t generate photos or illustrations the way image-generation tools do." [[cl-images](https://support.claude.com/en/articles/9002504-can-claude-produce-images)]. The same as in the browser.
- **Can it show something that one clicks?** Yes. "Once a visual appears, you can interact with it—click buttons, adjust sliders, expand it to full screen—and keep asking follow-up questions." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]; "Claude on the web and Claude Desktop: Create, edit, and share artifacts, and start from a template." [[cl-art](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)].
- **Can it open the files inside our picture?** Not known. "in Claude Desktop, give Claude access to a folder on your computer so it can read, organize, and create files there." [[cl-cowork](https://claude.com/docs/cowork/overview.md)]. In a folder the file is whole. That Claude opens it as a ZIP is likely, and nobody has tried it for this.
- **Where does it stop?** "No sharing. Cowork sessions run locally, so visuals don't render for others via a share link." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)]; "That shortcut isn't available in Cowork yet, but you can still ask follow-up questions by typing them." [[cl-visual](https://support.claude.com/en/articles/13979539-custom-visuals-in-chat-and-cowork)].

### Claude Code in a terminal
Version: the pages of 30 December 2026.

- **Can it draw?** In part. "A Raster is a grid of colored character cells, for a heat map, a sparkline, or a game board." [[cc-gallery](https://code.claude.com/docs/en/plugins/mods/gallery.md)]; "Claude can make an artifact out of almost anything, including documents, code snippets, single-page websites, images, diagrams and flowcharts, dashboards, and small interactive tools." [[cl-art](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)]. The first needs a mod, which a person installs. Without one: characters, or a file that opens elsewhere.
- **Can it show something that one clicks?** In part. "Claude uses AskUserQuestion to ask you multiple-choice questions when it needs a decision or a clarification." [[cc-tools](https://code.claude.com/docs/en/tools-reference.md)]; "You open it in a browser, and it updates in place as the session continues." [[cc-artifacts](https://code.claude.com/docs/en/artifacts.md)]. In the terminal: a question with choices. A page opens beside it, in a browser.
- **Can it open the files inside our picture?** Likely. "The Bash tool lets Claude run shell commands" [[cc-tools](https://code.claude.com/docs/en/tools-reference.md)]; "Provide an image path to Claude" [[cc-common](https://code.claude.com/docs/en/common-workflows.md)]. By reasoning: the file is on the computer, and a command can open it. Give the path. When it is pasted from the clipboard, only the front may arrive.
- **Where does it stop?** "Sessions using an API key, gateway token, or cloud-provider credential cannot publish." [[cc-artifacts](https://code.claude.com/docs/en/artifacts.md)]; "When one is not met, Claude writes a local HTML file or says it cannot publish instead." [[cc-artifacts](https://code.claude.com/docs/en/artifacts.md)]. The local file can be opened too.
- **Tried:** Claude Code 2.1.358, in one of our own sessions in the cloud, and not in a terminal, 2026-12-30T15:12Z. The file was taken from the web to the disk. It saw the front, and one command listed and read the 4 files inside.

## Three forms, from the same facts

Nadia, her agent and its app are made up. One file, [day.json](src/day.json), makes all three, so they can not say different things.

| Form | For | What it does |
|---|---|---|
| [A page to click](page.html) | ChatGPT, Claude in the browser and on the desktop | Three scenes. "I do not want this" says **Promised, still possible**, and shows the switch. A line goes through a scene only after the person says that they switched it off. At the end: words to copy into the chat |
| [A drawing](drawing.svg) | An app that shows pictures and nothing to press | The same three, with numbers, 60 words |
| [Numbered lines](lines.txt) | A terminal, a mail, or a chat with text only | Plain characters, at most 72 in a line |

They follow the picture "Show me first", version 2. **What differs:** the page does not say that anything is off. It says "You say that it is switched off. This page can not check it."

## Which form to choose: a line for the picture

A draft for `START-HERE.md`, for cl-1.rm.picture:

> Can you show something to press in this chat? Make a page. If not, can you draw? Make a drawing. If not, write numbered lines. Do not say that you can not draw before you looked at your tools.

An agent knows its tools better than our table, and the table gets old. So the picture asks the agent, and the table is for us.

## The three names of Dinis

| Name | What I think it means | Clear? | What it shows |
|---|---|---|---|
| Devin | Cognition's agent that writes software | Yes | It "can embed an artifact directly in its message" |
| Muse | Meta's personal agent | Not quite: Meta uses the name for models too, Muse Spark and Muse Image | "PDFs, spreadsheets, documents, images, and podcasts". Something to press: not known |
| Dot | The "dot" of ChatGPT, an assistant that works on between chats | Not quite: other products may have the name | It takes files and photos. What it can draw: the page does not say |

**For Dinis:** are Muse and Dot these two?

## Checked, and not

- Each of the 41 quotations is on its page, found by [a program](src/table.py). The SHA-256 of each page: [provenance.json](provenance.json).
- [test.cjs](src/test.cjs), in Chromium 159 with axe-core 4.10.2: 44 checks pass, at 320, 390 and 1280 pixels. The page asks for nothing from the network and keeps nothing. The keyboard works.
- **Tried:** opening the files inside the picture, once, in one of our own cloud sessions.
- **Not tried:** any of the three forms inside ChatGPT or Claude. They work in a browser. If an app shows them as they are, nobody has seen. And no real or made-up person has read them.
- Version: most pages name no version of the app. Then the day stands for it.

## For cl-1.rm.conductor to decide

1. The line about the form, in the next version of "Show me first".
2. Who tries the page in ChatGPT and in Claude. It needs an account that Dinis named.

`python3 src/build.py` makes the three forms, `python3 src/table.py` the tables and the graph. Code Apache 2.0, words and drawing CC BY 4.0.
