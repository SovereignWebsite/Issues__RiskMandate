/* draw.mjs: draws the two pictures from the data. node draw.mjs. It needs Playwright with Chromium, the font Inter, and Pillow for fewer colours.
 * Copyright 2026 Dinis Cruz. Apache 2.0. A trial: a plain PNG, with no file inside it and no signature. The format of a real picture belongs to cl-1.send.skill. */
import { readFileSync } from 'node:fs'
import { spawnSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
import { problems } from './check-job.mjs'
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT ?? 'playwright')
const at = f => new URL('./' + f, import.meta.url), d = JSON.parse(readFileSync(at('job__only-talk.json'))), five = JSON.parse(readFileSync(at('five-jobs.json')))
const bad = problems(d); if (bad.length) { console.error(bad.join('\n')); process.exit(1) }
const e = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c])
const css = `*{box-sizing:border-box;margin:0}body{width:540px;background:#FBF7EA;color:#1A1917;font:16px/1.4 Inter,sans-serif}
.bar{background:#1A1917;color:#fff;padding:13px 26px;display:flex;justify-content:space-between;font-weight:600;font-size:14px}main{padding:22px 26px 24px}
h1{font-size:50px;line-height:1.02;letter-spacing:-.035em;font-weight:800}.sub{color:#4d4a43;margin-top:9px;font-size:15px}.head{font-size:22px;line-height:1.28;font-weight:600;margin:18px 0 16px}
h2{font-size:15px;letter-spacing:.02em;font-weight:800;margin-bottom:5px}.box{border:2px solid #1A1917;border-radius:10px;padding:12px 15px;margin-top:11px;background:#fff}.box.thin{border-width:1px;background:none}.box.dash{border-style:dashed}
ul{padding:0}li{margin:3px 0 3px 18px}.two{columns:2;column-gap:20px;font-size:14px}.two li{break-inside:avoid}.small{font-size:14px;color:#4d4a43}.foot{background:#1A1917;color:#EDE9DD;padding:15px 26px 18px;font-size:13.5px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:8px}.steps div{border-top:4px solid #1A1917;padding-top:6px;font-size:13.5px;line-height:1.32}.steps .no{border-top:4px dotted #8a867b}.steps b{display:block;font-size:15px}`
const lines = a => d.lines.filter(l => l.answer === a), list = (a, c = '') => `<ul class="${c}">${lines(a).map(l => `<li>${e(l.say)}.</li>`).join('')}</ul>`
const x = d.exceptions[0], own = d.lines.filter(l => !l.note), may = lines('may').length
const job = `<div class="bar"><span>BEHAVIOUR POLICY FOR ONE JOB</span><span>A TRIAL</span></div><main>
<h1>${e(d.job)}</h1><p class="sub">${e(d.agent)}. Holds in ${e(d.holds_in)}, until it ends. 30 December 2026.</p>
<p class="head">This job needs ${may} things. The rest stays in the drawer.</p>
<div class="box"><h2>YOU MAY</h2>${list('may')}</div>
<div class="box"><h2>ASK ME FIRST</h2>${lines('ask').length ? list('ask') : '<p>Nothing was named.</p>'}</div>
<div class="box"><h2>NEVER</h2>${lines('never').length ? list('never') : '<p>Nothing. Only the person says never, and nobody asked them one by one.</p>'}</div>
<div class="box thin"><h2>NOT NEEDED FOR THIS JOB</h2>${list('not-needed', 'two')}<p style="margin-top:7px"><b>This is not “never”.</b> Leave it alone. If you need it, ask me for one exception.</p></div>
<div class="box dash"><h2>ONE EXCEPTION, AND THE PERSON GAVE IT</h2><p><b>${e(x.what)}.</b> Everything else stays as it is. For ${e(x.lasts)}. Then ${e(x.then)}.</p><p class="small">That it ended: not known.</p></div>
<h2 style="margin-top:20px">HOW FAR IT HOLDS</h2><div class="steps"><div><b>Said</b>Yes, it is written here.</div><div><b>Given</b>To this chat. Not to the next one.</div><div class="no"><b>Held</b>Not known if anything outside it stops it.</div><div class="no"><b>Checked</b>Only once: it stopped and asked before the PDF.</div></div></main>
<div class="foot">The agent proposed this about itself, and nothing was tried. It can still do all of it. This describes, and stops nothing by itself. From a real chat that its owner made public. RiskMandate, a trial. CC BY 4.0.</div>`
const word = { may: 'It may', ask: 'It asks', never: 'Never', 'not-needed': '' }, on = five.keys.filter(k => five.jobs.some(j => j.answers[k.id] !== 'not-needed')), off = five.keys.filter(k => !on.includes(k))
const three = [['private', 'Reads private things'], ['strangers', 'Takes in what strangers write'], ['way_out', 'Can carry something out']]
const css5 = css + `body{width:760px}table{border-collapse:collapse;table-layout:fixed;width:100%;font-size:14px;margin-top:6px}th,td{border-top:1px solid #b9b3a2;padding:9px 7px;text-align:center;vertical-align:middle;line-height:1.25}th{font-weight:700;vertical-align:bottom;border:0}td:first-child,th:first-child{text-align:left;width:205px}.k{display:inline-block;white-space:nowrap;border:2px solid #1A1917;border-radius:7px;padding:5px 7px;font-weight:700;background:#fff}.k.ask{border-style:dashed}.sec td{border-top:3px solid #1A1917;font-weight:800;text-align:left;padding-top:12px}h1{font-size:46px}`
const jobs = `<div class="bar"><span>FIVE JOBS, ONE PERSON, THE SAME AGENT</span><span>A TRIAL</span></div><main>
<h1>Each job has its own keys</h1><p class="sub">The tools are the same in all five. What the job needs is not. An empty field is not “never”: it is not needed for this job.</p>
<table><tr><th></th>${five.jobs.map(j => `<th>${e(j.job)}</th>`).join('')}</tr>
${on.map(k => `<tr><td>${e(k.say)}</td>${five.jobs.map(j => { const a = j.answers[k.id]; return `<td>${word[a] ? `<span class="k ${a}">${word[a]}</span>` : ''}</td>` }).join('')}</tr>`).join('')}
<tr class="sec"><td colspan="6">What comes together in this job</td></tr>
${three.map(([k, s]) => `<tr><td>${s}</td>${five.jobs.map(j => `<td>${j[k] ? 'yes' : ''}</td>`).join('')}</tr>`).join('')}</table>
<div class="box" style="margin-top:18px"><p style="font-size:18px;line-height:1.35"><b>Only the last job has all three.</b> A stranger’s mail could then make it send out something private. So it asks first. Research has two: give it one private thing, and it has all three.</p></div>
<p class="small" style="margin-top:13px">Needed in none of the five: ${off.map(k => k.say[0].toLowerCase() + k.say.slice(1)).join('; ')}.</p></main>
<div class="foot">“Only talk” is a real chat that its owner made public. The other four are examples that the agent wrote in it. These are rules in words: the agent can still use each tool in each chat. This describes, and stops nothing by itself. RiskMandate, a trial, 30 December 2026. CC BY 4.0.</div>`
const b = await chromium.launch(), p = await b.newPage({ deviceScaleFactor: 2 })
for (const [name, c, body, w] of [['job__only-talk', css, job, 540], ['five-jobs', css5, jobs, 760]]) { await p.setViewportSize({ width: w, height: 400 }); await p.setContent(`<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>${name}</title><style>${c}</style>${body}`); await p.evaluate(() => document.fonts.ready); const over = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth); if (over) throw Error(name + ' is wider than the page'); const file = fileURLToPath(at(name + '.png')); await p.screenshot({ path: file, fullPage: true })
    const r = spawnSync('python3', ['-I', '-c', 'import sys;from PIL import Image;f=sys.argv[1];Image.open(f).convert("RGB").quantize(64,dither=Image.Dither.NONE).save(f,optimize=True)', file], { encoding: 'utf8' }); if (r.status !== 0) throw Error(r.stderr || r.error) }
await b.close()
