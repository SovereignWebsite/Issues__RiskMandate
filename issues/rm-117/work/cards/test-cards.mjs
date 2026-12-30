/* test-cards.mjs: node --test test-cards.mjs. Copyright 2026 Dinis Cruz. Apache 2.0. */
import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { problems, CLOSING } from './check-cards.mjs'
import { licence, exception, plain } from './cards.mjs'
const load = f => JSON.parse(readFileSync(new URL(f, import.meta.url))), ended = () => load('./example__ended.json'), open = () => load('./example__open.json')
for (const f of ['./example__open.json', './example__ended.json']) test(f, () => assert.deepEqual(problems(load(f)), []))
const wrong = (name, say, change, from = ended) => test('refused: ' + name, () => { const d = from(); change(d, d.exceptions[0]); assert.match(problems(d).join(' '), say) })
const right = (name, change, from = ended) => test('allowed: ' + name, () => { const d = from(); change(d, d.exceptions[0]); assert.deepEqual(problems(d), []) })
for (const k of CLOSING) wrong('ended, and nothing said about ' + k, /has ended|has to say if/, (d, e) => { delete e[k] })
for (const k of CLOSING) right('ended, with "not known" for ' + k, (d, e) => { if (k === 'not_approved') e.used.pop(); e[k] = 'not known' })
right('ended, and nothing was used', (d, e) => { e.used = []; e.not_approved = 'none that I know of' })
wrong('ended, and no time', /when it ended is missing/, (d, e) => { delete e.ended_at; e.ended = 'not known' })
wrong('open, and it says already what was used', /it is open, so used/, (d, e) => { e.used = [] }, open)
wrong('an exception that names only the result', /name what it opens/, (d, e) => { e.opens = [] }, open)
wrong('something opened that is in no line', /name the line that it opens/, (d, e) => { e.opens[0].line = 'nothing' }, open)
wrong('an exception that opens a never', /the person said never/, (d, e) => { e.opens[0].line = 'send' }, open)
wrong('used, not opened, and not told', /the card does not say so/, (d, e) => { e.not_approved = 'none that I know of' })
wrong('used and not opened, and "not known" if it was approved', /the card does not say so/, (d, e) => { e.not_approved = 'not known' })
wrong('not approved, and not under used', /missing under used/, (d, e) => { e.used.pop() })
wrong('told as not approved, and it was opened', /so it was approved/, (d, e) => { e.not_approved.push(e.used[0]) })
wrong('the rule does not hold again, and not why', /If not, why/, (d, e) => { e.holds_again = { yes: false } })
right('the rule does not hold again, and why', (d, e) => { e.holds_again = { yes: false, why: 'The other model does not have the first part of the chat.' } })
wrong('two open at once', /Two exceptions are open/, d => { d.exceptions.push({ ...d.exceptions[0], number: 2 }) }, open)
wrong('an exception that is gone from the list', /none is taken away/, (d, e) => { e.number = 2 })
wrong('a harm that the agent said no to', /only the person says it/, d => { d.must_not_happen[0].said_by = 'agent' })
wrong('no word about harms', /must_not_happen is missing/, d => { delete d.must_not_happen })
wrong('no word about the app', /what the app may do/, d => { delete d.app_may })
wrong('agreed, and not in whose words', /the words of the person/, d => { d.agreed = { by: 'person' } })
right('not agreed yet', d => { d.agreed = 'not yet' })
test('a no to a harm is no never for a tool', () => { const c = Object.fromEntries(licence(ended()).rows); assert.ok(c['Must not happen'].includes('wrong date')); assert.ok(!c.Never.includes('wrong date')) })
test('the real try would be refused: its exception did not name what it opened', () => assert.match(problems(load('../job__only-talk.json')).join(' '), /name what it opens/))
test('the text has the lines of templates/cards.md, in its order', () => {
    const labels = t => t.split('\n').filter(l => /^[A-Z][^:“]*: /.test(l)).map(l => l.split(':')[0])
    assert.deepEqual(labels(plain(licence(ended()))), ['The job', 'Holds in', 'You may', 'Ask me first', 'Never', 'Must not happen', 'Not needed', 'The app', 'Exception', 'Agreed by'])
    assert.deepEqual(labels(plain(exception(ended(), 1))), ['For', 'Opens', 'Stays closed', 'Ends', 'Given by', 'Used', 'Not approved, and used all the same', 'Changed by the app meanwhile', 'The behaviour policy holds again'])
    assert.ok(plain(licence(open())).includes('Exception:        One PDF of the letter'))
})
