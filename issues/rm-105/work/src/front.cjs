/* node front.cjs OUTPUT_FOLDER: front.html as a PNG, and as JPEG copies. No word may leave its box. Apache 2.0. */
const { chromium } = require('playwright'), out = process.argv[2]
;(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } }); await p.goto('file://' + __dirname + '/front.html')
  const r = await p.evaluate(() => { const q = s => document.querySelector(s).getBoundingClientRect(), last = [...document.querySelectorAll('.agent p:not(.from)')].pop().getBoundingClientRect(); return { person: q('.person').bottom, agent: q('.agent').top, last: last.bottom, from: q('.from').top, small: Math.min(...[...document.querySelectorAll('p,h1,div,b')].map(e => parseFloat(getComputedStyle(e).fontSize))) } })
  console.log(r); if (r.person > r.agent || r.last > r.from) { console.log('NOT RIGHT: the words do not fit'); process.exitCode = 1 }
  await p.screenshot({ path: out + '/front.png' }); await b.close() })()
