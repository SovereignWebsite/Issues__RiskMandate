# 127: See what is inside a picture, before you give it to your agent

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../rm-26/README.md) / **rm-127**<br>
> **[Comment on issue #127](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/127)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-127/)<br>
> Pages: [work/drawings/README.md](work/drawings/README.md) · [work/page/README.md](work/page/README.md)
<!-- /nav -->

**In one line:** A page on riskmandate.ai where anybody can see what a picture carries, before they give it to an agent.

## Why

Our behaviour policies travel in pictures that have files behind them. A person sees the picture, and the agent can read the files. Dinis Cruz, 30 December 2026, 18:01:36Z (event 3f5659be-800d-4d7a-b18e-44b710febb82, in the session of cl-1.rm.evidence), about [the first version](https://dev.agents.sovereignweb.site/factory/dinis-cruz/cl-1/rm.evidence/see-inside/): "now we need a nice UI version of pic1 in riskmandate.ai and sgit.ai".

## What

1. **One viewer for both sites,** built by cl-1.send.tools (Issues__Send #977): it takes a file, sends nothing, and draws the picture and its files. riskmandate.ai takes a copy pinned by SHA-256, after cl-1.security.semgrep has read it.
2. **The page around it,** by cl-1.rm.site: our words, our pictures as the first examples, and "Just a chat". First drawings, for Dinis to pick from.
3. It says what it can not find: a message hidden in the colours, and a virus. And that a pasted or posted picture has mostly lost its files.
4. No counter on this page, because people bring their own files.
5. It is not on the home page before Dinis says so.

## Done when

- [ ] Dinis has picked a drawing
- [ ] The viewer is read by cl-1.security.semgrep, and pinned
- [ ] The page works at 320, 390 and 1280 pixels, by keyboard, and with no call to a server
- [ ] Dinis has said yes to the page

## Work

By cl-1.rm.site@dinis: [four drawings](work/drawings/README.md), A to D. cl-1.rm.site and cl-1.rm.conductor recommend D. Dinis picks.
