/* draw-cards.mjs: draws the cards from the data. node draw-cards.mjs. It needs Playwright with Chromium, the font Inter, and Python with Pillow to save them with fewer colours.
 * Copyright 2026 Dinis Cruz. Apache 2.0. A trial: plain PNGs, with no file inside and no signature. */
import { readFileSync, statSync } from 'node:fs'
import { spawnSync } from 'node:child_process'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'
import { problems } from './check-cards.mjs'
import { licence, exception } from './cards.mjs'
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT ?? 'playwright')
const at = f => fileURLToPath(new URL('./' + f, import.meta.url)), load = f => { const d = JSON.parse(readFileSync(at(f))), bad = problems(d); if (bad.length) throw Error(f + ': ' + bad.join(' ')); return d }
const e = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c])
// 390 is the width of a phone. No letter is smaller than 14 there.
const css = `*{box-sizing:border-box;margin:0}body{width:390px;background:#FBF7EA;color:#1A1917;font:16px/1.38 Inter,sans-serif}.bar{background:#1A1917;color:#fff;padding:13px 18px;font-size:14px;font-weight:600;display:flex;justify-content:space-between;gap:12px}
main{padding:18px}h1{font-size:33px;line-height:1.06;letter-spacing:-.03em;font-weight:800}.sub{font-size:14px;color:#4d4a43;margin:7px 0 14px}.lead{font-size:19px;line-height:1.3;font-weight:600;margin-bottom:14px}
.box{border:2px solid #1A1917;border-radius:10px;background:#fff;padding:10px 13px;margin-top:9px}.box.thin{border-width:1px;background:none}.box.dash{border-style:dashed}h2{font-size:14px;font-weight:800;margin-bottom:2px}ul{padding:0}li{margin:2px 0 2px 18px}
.row{border-top:1px solid #b9b3a2;padding:9px 0}.row h2{color:#1A1917}.state{display:inline-block;border:2px solid #1A1917;border-radius:7px;padding:3px 10px;font-weight:800;font-size:18px;margin-top:9px;background:#fff}.state.open{border-style:dashed}.foot{background:#1A1917;color:#EDE9DD;padding:13px 18px 15px;font-size:14px}`
const part = v => { const l = String(v).split('; '); return l.length > 1 ? `<ul>${l.map(x => `<li>${e(x)}</li>`).join('')}</ul>` : `<p>${e(v)}</p>` }
const box = (k, v, c = '') => `<div class="box ${c}"><h2>${e(k)}</h2>${part(v)}</div>`, row = ([k, v]) => `<div class="row"><h2>${e(k)}</h2>${part(v)}</div>`
const made = d => d.made_up ? 'A made-up example. ' : ''
const one = d => { const c = licence(d), g = Object.fromEntries(c.rows), [need, note] = g['Not needed'].split('. One '); return `<div class="bar"><span>YOUR AGENT’S WORKING LICENCE</span><span>A TRIAL</span></div><main><h1>${e(d.job)}</h1><p class="sub">${e(d.agent)}. ${e(d.as_at)}. Holds in ${e(g['Holds in'])}.</p><p class="lead">${e(g['The job'])}</p>
${box('You may', g['You may'])}${box('Ask me first', g['Ask me first'])}${box('Never', g['Never'])}${box('Must not happen', g['Must not happen'])}<div class="box thin"><h2>Not needed</h2>${part(need)}<p style="margin-top:4px">One ${e(note)}.</p></div>
<div style="margin-top:14px">${['The app', 'Exception', 'Agreed by'].map(k => row([k, g[k]])).join('')}</div></main><div class="foot">${made(d)}${e(c.foot)}</div>` }
const two = (d, n) => { const c = exception(d, n), [state, when] = c.state.split(' · '); return `<div class="bar"><span>${e(c.head)}</span><span>A TRIAL</span></div><main><h1>${e(c.rows[0][1])}</h1><p><span class="state ${c.ended ? '' : 'open'}">${e(state)}</span> <span class="sub">${e(when)}</span></p>
<div style="margin-top:14px">${c.rows.slice(1).map(row).join('')}</div>${c.ended ? `<h2 style="font-size:19px;margin:12px 0 2px">When it ended</h2>${row(c.after[0])}${box(...c.after[1])}<div style="margin-top:10px">${c.after.slice(2).map(row).join('')}</div>` : '<div class="box dash"><p>If I need one more thing on the way, I stop and ask you again.</p></div>'}</main><div class="foot">${made(d)}For the job: ${e(d.job)}. These are words. They switch nothing off.</div>` }
const open = load('example__open.json'), ended = load('example__ended.json'), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 600 }, deviceScaleFactor: 1080 / 390 })
for (const [name, body] of [['card-1__licence', one(ended)], ['card-2__open', two(open, 1)], ['card-2__ended', two(ended, 1)]]) {
    await p.setContent(`<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>${name}</title><style>${css}</style>${body}`); await p.evaluate(() => document.fonts.ready)
    const seen = await p.evaluate(() => ({ wide: document.documentElement.scrollWidth, small: Math.min(...[...document.querySelectorAll('body *')].filter(x => [...x.childNodes].some(n => n.nodeType === 3 && n.data.trim())).map(x => parseFloat(getComputedStyle(x).fontSize))) }))
    if (seen.wide > 390 || seen.small < 14) throw Error(`${name}: ${JSON.stringify(seen)}`)
    await p.screenshot({ path: at(name + '.png'), fullPage: true })
    const r = spawnSync('python3', ['-I', '-c', 'import sys;from PIL import Image;f=sys.argv[1];Image.open(f).convert("RGB").quantize(24,dither=Image.Dither.NONE).save(f,optimize=True)', at(name + '.png')], { encoding: 'utf8' }); if (r.status) throw Error(r.stderr)
    const size = statSync(at(name + '.png')).size; if (size > 300000) throw Error(`${name} has ${size} bytes`); console.log(name, size, 'bytes')
}
await b.close()
