/* cards.mjs: the two cards as text, from the data. node cards.mjs FILE [number of the exception]
 * The lines and their order are those of templates/cards.md in picture A, version 6. Copyright 2026 Dinis Cruz. Apache 2.0. No packages. */
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
import { problems } from './check-cards.mjs'
const join = (l, none) => l.length ? l.join('; ') : none, or = (v, none) => Array.isArray(v) ? join(v, none) : v
const says = (d, a) => d.lines.filter(l => l.answer === a).map(l => l.say)
/** Card 1, as a head and a list of [label, words]. */
export function licence(d) {
    const open = (d.exceptions ?? []).find(e => e.state === 'open')
    return { head: "YOUR AGENT'S WORKING LICENCE", state: `${d.agent} · ${d.job} · ${d.as_at}`, foot: 'These are words. They switch nothing off.', rows: [
        ['The job', d.job_in_words], ['Holds in', `${d.holds_in}, until ${d.until}`], ['You may', join(says(d, 'may'), 'nothing')], ['Ask me first', join(says(d, 'ask'), 'nothing chosen')], ['Never', join(says(d, 'never'), 'nothing said')],
        ['Must not happen', join(d.must_not_happen.map(h => h.say), 'nothing said')], ['Not needed', join(says(d, 'not-needed'), 'nothing') + '. One exception can open it, one time'], ['The app', or(d.app_may)], ['Exception', open ? `${open.what}, until: ${open.lasts}` : 'none open'], ['Agreed by', d.agreed === 'not yet' ? 'not yet' : `the person, ${d.agreed.at}: “${d.agreed.words}”`]] }
}
/** Card 2, the same way. While it is open, the second list is empty. */
export function exception(d, number) {
    const e = d.exceptions.find(e => e.number === number), ended = e.state === 'ended'
    return { head: `EXCEPTION ${e.number}`, state: `${e.state.toUpperCase()} · ${ended ? e.ended_at : e.given_at}`, ended, rows: [['For', e.what], ['Opens', join(e.opens.map(o => o.name))], ['Stays closed', 'everything else'], ['Ends', e.lasts], ['Given by', `the person: “${e.given_words}”`]],
        after: ended ? [['Used', or(e.used, 'nothing')], ['Not approved, and used all the same', or(e.not_approved)], ['Changed by the app meanwhile', or(e.app_changed, 'nothing that I saw')], ['The behaviour policy holds again', e.holds_again === 'not known' ? 'not known' : e.holds_again.yes ? 'yes' : `no: ${e.holds_again.why}`]] : [] }
}
/** A card as plain text, for a chat. */
export function plain(c) {
    const put = rows => rows.map(([k, v]) => (k + ': ').padEnd(18) + v)
    return [c.head.padEnd(33) + c.state, ...put(c.rows), ...(c.after?.length ? ['', 'When it ended:', ...put(c.after)] : []), ...(c.foot ? [c.foot] : [])].join('\n')
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    const d = JSON.parse(readFileSync(process.argv[2])), bad = problems(d); if (bad.length) { console.error(bad.join('\n')); process.exit(1) }
    console.log(plain(process.argv[3] ? exception(d, Number(process.argv[3])) : licence(d)))
}
