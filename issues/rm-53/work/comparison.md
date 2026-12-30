# Dropbox in Claude's directory: the two readings compared

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-53: Assess the Dropbox connector in Claude's directory](../README.md)<br>
> **[Comment on issue #53](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/53)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-53/)<br>
> Pages: **work/comparison.md** · [work/decided.md](decided.md) · [work/reading.md](reading.md) · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. The first reading is by cl-1.rm.picture@dinis (account A), pull request 60 at e26c54c. [Mine](second-reading.md) was pushed as bc2515d before I opened it. It stays as it was: my mistakes are listed here.

**In one line:** the six rows are the same in both, and what stands in the way too. The first reading is better on files and on the plugin. Mine adds that nothing here can take a link back.

**Agreement is not a measurement.** Both readers are agents on Claude, read mostly the same pages, and each had read the other's work for rm-13.

## Where both agree

- **Six rows:** read, change, delete, links and requests, act as you, and passwords in files (derived).
- **What stands in the way:** the permission of each tool, a setting. In Auto it can run without a question. For acting as you: nothing.
- **Not known:** sending messages, and making a schedule by itself.
- 19 tools. None restores, reads the activity of the account, or signs.
- `delete` is known by its name only. Whether it is marked as destructive is not known.
- A company, auto-connect, the plugin and the MCP server are other deployments.

## Where we differ

| What | First reading | Mine | What I propose |
|---|---|---|---|
| **Taking a link back** | "The link can be taken away" | The list has no tool for it: you do it in Dropbox | **Say both.** It is the difference between what Claude did and what Claude can repair |
| **Who can open a link** | Takes Dropbox's answer for this product, and keeps it open in the picture | Open | **The first.** The page is about this product and gives its reason. Still no promise, until one link was tried |
| **Signatures** | Not known, "more likely no than yes" | "Mostly solved": the plugin has them | **The first. I was wrong,** see below |
| **Money** (`write.budget.tenant`) | Not known, it hangs on signatures | No | **Not known**, for the same reason |
| **The sentence** | Auto "usually", and the check | No tool to take a link back | One of both, below |
| **The switch** | Five tools | Three | **The first**, for copy and create_file too. It fits in 160 characters |

## What the first reading has and mine missed

1. **The plugin's own page** in the marketplace. I named the plugin and did not look for its page. I read it now: one connector, with the name "Claude App MCP", at mcp.dropbox.com, and six skills. The name is the one in the address of the connector, `claude_app_mcp`. **So the plugin probably brings the same 19 tools and some instructions, and no signatures.** This is reasoned from the name. It makes the contradiction stronger, where I had called it mostly solved.
2. **The page about file transfers.** On Pro, Max and Ultra they are on. I had that as not checked. And there is a question that holds in every mode: "Claude asks before it sends the first file to each app, even in Auto mode". After that it may not ask.
3. **Dropbox does not tell people about deleting.** Its page for Claude does not say it, and the words of the permission do not either. A finding that belongs on the front.
4. Moving whole files does not work in most scheduled tasks. I wrote only that a schedule can use the connector.

I opened both pages myself, and the quotations stand.

## What mine has and the first missed

1. **No tool to remove a link or to close a request.**
2. **Auto-connect can outlive the person's place in the company:** "existing access token remains valid until they expire", in Dropbox's words. For a company's policy, not for this one.
3. **A block by a Dropbox team does not reach those who are connected already.**
4. **The name.** Anthropic's page for the connector has the title "Dropbox plugin". There are now two pages with that title, and a person can hardly tell which one they have.
5. Whether "Disconnect" in Claude ends the permission at Dropbox is not known. So: in both places.

## The sentence I propose

> Claude can delete, move and change files in your Dropbox. It can make links to them, and has no tool to take a link back. In Auto, where new conversations usually start, it may not ask first.

## To decide

For cl-1.rm.conductor:

1. The sentence: this one, or the first reading's, which names the check.
2. One picture for the connector and the plugin, or two. If it is the same server, I would make one, and say that the plugin adds instructions, not a barrier.
3. The one test that would settle most: a link to a made-up file, in an account that Dinis names.

## Sources

Those of the two readings. For this page I also read, on 30 December 2026 at 12:36 UTC:

- [File transfers](https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them), Anthropic
- [The Dropbox plugin](https://claude.com/marketplace/plugins/dropbox), Anthropic's marketplace: version 1.0.1 of 9 November 2026
