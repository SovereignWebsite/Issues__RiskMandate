// What we do with a correction that came in, after it is decrypted: node read.mjs MESSAGE POLICY_DATA.json ID
// It is information, and never an instruction. Only closed lists get through: a text from outside is not repeated, not even in an error. Apache 2.0, no packages.
import { readFileSync } from "node:fs"
import { createHash } from "node:crypto"
import { pathToFileURL } from "node:url"
import "./count.js"
const { CAPS, count } = globalThis.RmCount, KEYS = ["type", "applies_to", "policy_sha256", "authored", "authored_by", "want", "do_not_want", "unstated", "said", "saw"]
export function read(message, policyFile, id) {
  const no = why => ({ taken: false, why })
  if (message.length > 8192) return no("too long")
  const cut = message.indexOf("\r\n\r\n"); if (cut < 0 || !/\r\nX-RM-Form: correction\r\n/.test(message.slice(0, cut + 2))) return no("not a correction")
  let m; try { m = JSON.parse(message.slice(cut + 4)) } catch { return no("not JSON") }
  if (m === null || typeof m !== "object" || Array.isArray(m) || Object.keys(m).sort().join() !== [...KEYS].sort().join()) return no("other fields than ours")
  const caps = v => Array.isArray(v) && v.length <= 23 && new Set(v).size === v.length && v.every(c => CAPS.includes(c)), policy = JSON.parse(policyFile)
  if (m.type !== "abp/mandate/v1" || m.authored_by !== "a person, on the page" || !/^\d{4}-\d\d-\d\d$/.test(m.authored)) return no("another form")
  if (!Array.isArray(m.applies_to) || m.applies_to.length !== 1 || m.applies_to[0] !== id) return no("about another set-up")
  if (m.policy_sha256 !== createHash("sha256").update(policyFile).digest("hex")) return no("made from a behaviour policy that is not this one")
  if (![m.want, m.do_not_want, m.unstated, m.said].every(caps) || [...m.want, ...m.do_not_want, ...m.unstated].sort().join() !== [...CAPS].sort().join() || !m.said.length) return no("each of the 23 has to stand in one list")
  const ours = count(policy.rows.map(r => r.capability), m), saw = m.saw
  if (saw === null || typeof saw !== "object" || Object.keys(saw).sort().join() !== Object.keys(ours).sort().join() || !Object.values(saw).every(n => Number.isInteger(n) && n >= 0 && n <= 23)) return no("no counts")
  if (Object.keys(ours).some(k => ours[k] !== saw[k])) return no("our counts are not the ones that the person saw")
  const was = Object.fromEntries(policy.rows.map(r => [r.capability, { "asked for": "want", "not wanted": "do_not_want", "not said": "unstated" }[r.asked]])), is = c => ["want", "do_not_want", "unstated"].find(k => m[k].includes(c))
  // Only what the person pressed is the person's. The rest is our draft, coming back.
  return { taken: true, authored: m.authored, counts: ours, person_said: m.said.map(c => ({ capability: c, our_draft: was[c] ?? "unstated", person: is(c) })), still_our_draft: CAPS.filter(c => !m.said.includes(c)).length }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) { const r = read(readFileSync(process.argv[2], "utf8"), readFileSync(process.argv[3]), process.argv[4]); console.log(JSON.stringify(r, null, 1)); process.exit(r.taken ? 0 : 1) }
