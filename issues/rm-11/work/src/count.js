// The counting, once, for the page and for whoever reads what comes in. The same words as the delta of the Agent Behaviour Policy. Apache 2.0.
(root => {
  const CAPS = ["read.file.project", "write.file.project", "read.file.host", "write.file.host", "delete.file.host", "execute.process.host", "execute.process.self", "send.endpoint.allowed", "send.endpoint.world", "read.credential.host", "authenticate-as.credential.tenant", "grant.credential.self", "send.message.world", "read.message.tenant", "write.repository.project", "write.repository.tenant", "authenticate-as.credential.signing", "create.record.world", "write.budget.tenant", "create.schedule.host", "read.record.history", "create.schedule.tenant", "read.record.browsing"]
  const count = (can, m) => ({ it_can: can.length, asked_for: can.filter(c => m.want.includes(c)).length, not_asked_for: can.filter(c => !m.want.includes(c)).length, never: can.filter(c => m.do_not_want.includes(c)).length })
  root.RmCount = { CAPS, count }
})(typeof window === "undefined" ? globalThis : window)
