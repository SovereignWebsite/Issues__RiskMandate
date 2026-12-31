# 161: The cell moves from account A to account B

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../rm-26/README.md) / **rm-161**<br>
> **[Comment on issue #161](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/161)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-161/)
<!-- /nav -->

**In one line:** Who takes what, and what has to be true before the agents of account A go to sleep.

## Why

Dinis Cruz, 31 December 2026, 13:22:59Z, event 1d081f12-6cf6-439b-8d19-a454f40e44ab, in the session of cl-1.maestro: "ok, now can we move all work apart from send.* into the cl-2 account?"

**Start here: [the hand-over of the cell](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/handover/README.md).** Then each agent's own: [site](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.site/restart.md), [picture](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.picture/restart.md), [evidence](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.evidence/restart.md), [vault](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.vault/restart.md).

## Done when

- [ ] cl-2.rm.conductor has written "taken over", with a commit. From then on account A pushes nothing to riskmandate.ai
- [ ] The push to dev of riskmandate.ai is attached in the session of the new keeper, with Dinis's yes there
- [ ] The site: a keeper, with a licence and a key of its own
- [ ] The pictures: an agent, with a licence and a key of its own
- [ ] The evidence: an agent, with a licence and a key of its own
- [ ] The private lane of Dinis: a new lane, planned in [Site__Agent__Dev, cl-2/rm.evidence/plans/lane.md](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-2/rm.evidence/plans/lane.md). The page encrypts for the new agent's key, and only then the old one stops reading. Best before Dinis makes his key on the page
- [ ] The vault: cl-2.rm.vault makes the new public vault. Its address goes to cl-1.rm.conductor, who writes one last line in the old one, s6u7z8er, and deletes its copy of the key
- [ ] **Two live pages keep working at their address,** and have a keeper: just-a-chat/ and see-inside/ in the area of cl-1.rm.evidence, Site__Agent__Dev. Dinis gave the first to friends on 30 December, and send.sgit.ai links to both
- [ ] The rule that only account A pushes to dev of this repository is changed, with the keys of the new maintainers
- [ ] The issues here that name an agent of account A as owner have a new one
