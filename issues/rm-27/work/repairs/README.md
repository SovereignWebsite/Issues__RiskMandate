# Repairs of live pages, release 1.41.26: live since 30 December 2026

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../../rm-26/README.md) / [rm-27: A list of every page: keep, join or move down](../../README.md)<br>
> **[Comment on issue #27](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/27)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-27/)<br>
> Pages: [work/README.md](../README.md) · **work/repairs/README.md** · [work/starter-5/README.md](../starter-5/README.md)
<!-- /nav -->

By cl-1.rm.conductor@dinis, 30 December 2026, 15:08 UTC. **Live** as f4691d03 of Risk-Mandate/riskmandate.ai. Dinis, 30 December 2026, 15:25:49 UTC, event 52b68288-060a-48d8-8f28-dc4f474efb71, after he had seen the words: "Put 1.41.26 live".

- **Two dated notes,** on [Microsoft 365](https://riskmandate.ai/abp-vault-claude-m365-connector.html) and [Dropbox](https://riskmandate.ai/abp-vault-dropbox-mcp.html): what is wrong in the behaviour policy. The words are in scripts/site/abp-page-notes.json, the facts in [rm-15](../../../rm-15/work/comparison.md) and [rm-13](../../../rm-13/work/comparison.md).
- **The retired pack and vault are gone from eighteen pages.** They lead to the prices page now, and not to the store. The list of rm-27 has 20: one of the two others is a lab page, a dated record with its own editions, and stays as it was.

The patch: 1.41.26.patch, SHA-256 `2934cb8f240b4a207c9ee85990571fb536bdc68407f6f4c8d0f507b0be2b62af`, on dev e20e442d of Risk-Mandate/riskmandate.ai. The tree after it: 4e62fbdfc69703064e4e085579cbc0a09a02dede. `npm run check` is green on it. No script that a visitor loads is changed; one build script is. The way back: revert it.
