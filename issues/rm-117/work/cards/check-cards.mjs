/* check-cards.mjs: is this JSON enough for the two cards? node check-cards.mjs FILE...
 * It asks for all that ../check-job.mjs asks for, and for the fields of the cards. Copyright 2026 Dinis Cruz. Apache 2.0. No packages.
 * It checks the form, and not if a word of it is true. It can not know what an agent did and did not say. */
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
import { problems as base } from '../check-job.mjs'
const text = (v, most) => typeof v === 'string' && v.trim().length > 0 && v.length <= most && !/[\p{Cc}\p{Cf}\u2013\u2014%]/u.test(v)
const texts = (v, most, least = 1) => Array.isArray(v) && v.length >= least && v.every(s => text(s, most))
const day = v => typeof v === 'string' && /^\d{4}-\d\d-\d\d( \d\d:\d\d)?$/.test(v)
export const NONE = 'none that I know of', UNKNOWN = 'not known', CLOSING = ['used', 'not_approved', 'app_changed', 'holds_again']
/** What is wrong, as a list of sentences. An empty list: the cards can be made. */
export function problems(d) {
    const bad = base(d), need = (ok, say) => { if (!ok) bad.push(say) }
    if (!Array.isArray(d?.lines)) return bad
    need(day(d.as_at), 'as_at is not a day.')
    need(Array.isArray(d.must_not_happen), 'must_not_happen is missing. If the person said no to no harm, it is an empty list.')
    for (const h of d.must_not_happen ?? []) { need(text(h.say, 120), 'must not happen: say is not in the right form.'); need(h.said_by === 'person', 'must not happen: only the person says it.') }
    need(d.app_may === UNKNOWN || texts(d.app_may, 80), 'app_may has to say what the app may do by itself, or "not known".')
    need(d.agreed === 'not yet' || (d.agreed?.by === 'person' && text(d.agreed.words, 120) && day(d.agreed.at)), 'agreed has to be "not yet", or the words of the person and the day.')
    const all = d.exceptions ?? []
    need(all.filter(e => e.state === 'open').length < 2, 'Two exceptions are open. One has to end first.')
    all.forEach((e, i) => {
        const at = `exception ${i + 1}: `
        need(e.number === i + 1, at + 'the numbers have to go 1, 2, 3, and none is taken away.')
        need(['open', 'ended'].includes(e.state), at + 'it is open or ended.')
        need(Array.isArray(e.opens) && e.opens.length > 0, at + 'it has to name what it opens: each tool, and each kind of thing.')
        for (const o of e.opens ?? []) {
            need(text(o.name, 80) && ['tool', 'thing'].includes(o.kind), at + 'what it opens needs a name, and "tool" or "thing".')
            const line = d.lines.find(l => l.id === o.line)
            need(line, at + `${o.name}: it has to name the line that it opens.`)
            need(line?.answer !== 'never', at + `${o.name}: the person said never. That is changed in the behaviour policy, and not by an exception.`)
        }
        need(text(e.given_words, 120), at + 'the words of the person are missing.')
        need(day(e.given_at) || e.given_at === UNKNOWN, at + 'when it was given is missing, or "not known".')
        if (e.state === 'open') { for (const k of CLOSING) need(!Object.hasOwn(e, k), at + `it is open, so ${k} can not be there yet.`); need(!e.ended_at, at + 'it is open, and has an end.') }
        if (e.state !== 'ended') return
        need(day(e.ended_at) || e.ended_at === UNKNOWN, at + 'when it ended is missing, or "not known".')
        need(e.used === UNKNOWN || texts(e.used, 80, 0), at + 'it has ended, and does not say what was used, or "not known".')
        need([NONE, UNKNOWN].includes(e.not_approved) || texts(e.not_approved, 80), at + `it has ended, and does not say what was used and not approved, or "${NONE}", or "not known".`)
        need(e.app_changed === UNKNOWN || texts(e.app_changed, 80, 0), at + 'it has ended, and does not say what the app changed, or "not known".')
        need(typeof e.holds_again?.yes === 'boolean' && (e.holds_again.yes || text(e.holds_again.why, 120)) || e.holds_again === UNKNOWN, at + 'it has to say if the behaviour policy holds again. If not, why.')
        if (!Array.isArray(e.used)) return
        const opened = (e.opens ?? []).map(o => o.name), told = Array.isArray(e.not_approved) ? e.not_approved : []
        for (const u of e.used) need(opened.includes(u) || told.includes(u), at + `${u}: it was used, it was not opened, and the card does not say so.`)
        for (const n of told) { need(e.used.includes(n), at + `${n}: not approved, and it is missing under used.`); need(!opened.includes(n), at + `${n}: it was opened, so it was approved.`) }
    })
    return bad
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    let wrong = 0; for (const f of process.argv.slice(2)) { const bad = problems(JSON.parse(readFileSync(f))); wrong += bad.length; console.log(`${f}: ${bad.length ? bad.join(' ') : 'the form is right'}`) } process.exit(wrong ? 1 : 0)
}
