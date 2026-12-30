# 32: Make it yours: change it, and leave with your licence

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../rm-26/README.md) / **rm-32**<br>
> **[Comment on issue #32](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/32)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-32/)
<!-- /nav -->

**In one line:** Say what you asked for, see the numbers change, and keep the result as a picture.

## Why

Somebody who changes a behaviour policy has understood it. And they have something of their own to keep or to show.

## What

Join the correction of rm-11 with a page. The person marks what they asked for and what they never did. The numbers are calculated again in the browser. They leave with a picture that holds their mandate, and says that they made it, on which day, and from what.

Work from the source, https://github.com/Risk-Mandate/riskmandate.ai (branch dev), and read its CLAUDE.md first. **Hand in here,** in the folder `work/` of this issue: a page that opens by itself, or a patch. Nothing goes on the live site from a task.

## Done when

- [ ] A changed mandate is saved as a picture and opened again, with the same numbers
- [ ] It never says that RiskMandate checked it
- [ ] Nothing leaves the browser

## Waits for

- [rm-11](../rm-11/): The correction comes back
- [rm-31](../rm-31/): The interview, on a page

## Since 30 December 2026: a builder that one can see

Dinis, in the session of cl-1.rm.conductor: "we need a tool that allows us to almost build in a very visual way, even with drag and drops, right? The the image, which basically becomes a zip".

**The idea to draw:** keys on the left. One drags each key to *yes*, *ask me first* or *never*. On the right, the picture draws itself at the same time, and below it one sees the files that go inside. Then one saves the picture. Every drag has a button too, for a phone and for a keyboard.

**What exists already, and is not built again:** the interview ([rm-31](../rm-31/)); the program that makes a picture, in the starter picture; and [the newsroom's tool](https://newsroom.sgit.ai/demos/a-picture-that-is-also-a-zip/index.html) that puts files in a picture, which is an experiment with no security review. The general tool for files in a picture belongs to the Send cell ([#857](https://github.com/SovereignWebsite/Issues__Send/issues/857)).

**First** the drawing of [rm-103](../rm-103/), because the builder uses the same steps.
