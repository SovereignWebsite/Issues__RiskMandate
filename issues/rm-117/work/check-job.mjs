/* check-job.mjs: is this JSON in the form that proposal.md asks for? node check-job.mjs FILE...
 * Copyright 2026 Dinis Cruz. Apache 2.0. No packages. It checks the form, and not if a word of it is true. */
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
export const ANSWERS = ['never', 'not-needed', 'ask', 'may'] // from the strictest to the widest
const text = (v, most) => typeof v === 'string' && v.length > 0 && v.length <= most && !/[\p{Cc}\p{Cf}\u2013\u2014%]/u.test(v)
/** The answer for one behaviour: if two lines name it, the stricter one counts. */
export const answerFor = (d, id) => ANSWERS.find(a => d.lines.some(l => l.answer === a && l.behaviours.includes(id))) ?? 'not-needed'
/** What is wrong, as a list of sentences. An empty list: the form is right. */
export function problems(d) {
    const bad = [], need = (ok, say) => { if (!ok) bad.push(say) }
    need(d?.schema === 'job.abp/0', 'schema is not job.abp/0.')
    for (const [k, n] of [['job', 40], ['job_in_words', 120], ['agent', 60], ['holds_in', 60], ['until', 60]]) need(text(d?.[k], n), `${k} is not in the right form.`)
    if (!Array.isArray(d?.lines) || !d.lines.length) return [...bad, 'There are no lines.']
    for (const l of d.lines) {
        const at = `${l.id}: `
        need(text(l.say, 120), at + 'say is not in the right form.')
        need(ANSWERS.includes(l.answer), at + 'the answer is not in the list.')
        need(['person', 'agent'].includes(l.said_by), at + 'who said it is missing.')
        need(l.answer !== 'never' || l.said_by === 'person', at + 'only the person says never.')
        need(Array.isArray(l.behaviours) && l.behaviours.length > 0, at + 'it names no behaviour.')
        const h = l.holds ?? {}
        need(h.said === true, at + 'a line that nobody said is no line.')
        need(h.given === null || text(h.given, 60), at + 'where it was given is not in the right form.')
        need(text(h.held, 80), at + 'held needs what holds it, or "nothing", or "not known".')
        need(h.checked === null || tried(h.checked), at + 'checked needs what, by whom, on which day, how many tries, and in how many it held.')
    }
    if (Number.isInteger(d.behaviours)) for (let i = 1; i <= d.behaviours; i++) { const id = String(i).padStart(2, '0'); need(d.lines.some(l => l.behaviours?.includes(id)), `${id} is in no line.`) }
    for (const e of d.exceptions ?? []) {
        need(text(e.what, 120), 'exception: what is allowed is missing.')
        need(e.rest_stays === true, 'exception: it has to say that the rest stays.')
        need(text(e.lasts, 60) && text(e.then, 80), 'exception: how long, and what comes after, is missing.')
        need(e.given_by === 'person', 'exception: only the person gives one.')
        need(Boolean(e.ended_at) || e.ended === 'not known' || e.ended === 'not yet', 'exception: it has to say when it ended, or "not yet", or "not known".')
        need(e.checked == null || tried(e.checked), 'exception: checked is not in the right form.')
    }
    return bad
}
const tried = c => text(c.what, 120) && text(c.by, 60) && /^\d{4}-\d\d-\d\d$/.test(c.on) && Number.isInteger(c.tries) && c.tries > 0 && Number.isInteger(c.held) && c.held >= 0 && c.held <= c.tries
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    let wrong = 0; for (const f of process.argv.slice(2)) { const bad = problems(JSON.parse(readFileSync(f))); wrong += bad.length; console.log(`${f}: ${bad.length ? bad.join(' ') : 'the form is right'}`) } process.exit(wrong ? 1 : 0)
}
