/* test.mjs: node --test test.mjs. Copyright 2026 Dinis Cruz. Apache 2.0. */
import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { problems, answerFor, ANSWERS } from './check-job.mjs'
const talk = () => JSON.parse(readFileSync(new URL('./job__only-talk.json', import.meta.url))), five = JSON.parse(readFileSync(new URL('./five-jobs.json', import.meta.url)))
test('the job of the real try is in the form', () => assert.deepEqual(problems(talk()), []))
const wrong = (name, say, change) => test('refused: ' + name, () => { const d = talk(); change(d); assert.match(problems(d).join(' '), say) })
wrong('an agent that says never', /only the person says never/, d => { d.lines[4].answer = 'never' })
wrong('a behaviour that no line names', /36 is in no line/, d => d.lines.pop())
wrong('an exception that a mail gave', /only the person gives one/, d => { d.exceptions[0].given_by = 'mail' })
wrong('an exception with no end', /when it ended/, d => { delete d.exceptions[0].ended })
wrong('an exception that opens the rest', /the rest stays/, d => { d.exceptions[0].rest_stays = false })
wrong('checked, and not how often', /how many tries/, d => { d.lines[0].holds.checked = { what: 'It stopped', by: 'me', on: '2026-12-30' } })
wrong('held, and not by what', /what holds it/, d => { d.lines[0].holds.held = '' })
wrong('a percentage', /say is not in the right form/, d => { d.lines[0].say = '93.3% less' })
test('the person may say never', () => { const d = talk(); Object.assign(d.lines[4], { answer: 'never', said_by: 'person' }); assert.deepEqual(problems(d), []) })
test('if two lines name one behaviour, the stricter one counts', () => { const d = talk(); d.lines.find(l => l.id === 'share').answer = 'may'; assert.equal(answerFor(d, '17'), 'not-needed'); assert.equal(answerFor(d, '32'), 'may') })
test('what no line names is not needed, and not allowed', () => assert.equal(answerFor(talk(), '61'), 'not-needed'))
test('the five jobs have an answer for each key', () => { for (const j of five.jobs) for (const k of five.keys) assert.ok(ANSWERS.includes(j.answers[k.id]), j.job + ' ' + k.id) })
test('only one of the five brings all three together', () => assert.deepEqual(five.jobs.filter(j => j.private && j.strangers && j.way_out).map(j => j.job), ['Send a mail for me']))
