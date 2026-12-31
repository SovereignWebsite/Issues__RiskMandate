/* node shot.cjs PAGE.html PICTURE.png. Stops if a word leaves its box. Apache 2.0. */
const { chromium } = require('playwright')
;(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 800 } }); await p.goto('file://' + process.argv[2])
  const r = await p.evaluate(() => ({ wide: document.documentElement.scrollWidth, out: [...document.querySelectorAll('p,h1,h2,span,b')].filter(e => { const q = e.getBoundingClientRect(); return q.right > 1050 || q.left < 20 }).map(e => e.textContent.slice(0, 40)), plain: [...document.querySelectorAll('.s h2,.s p,.s .l,.none')].map(e => e.textContent).join(' ').split(/\s+/).length }))
  console.log(process.argv[2].split('/').pop(), r); if (r.wide > 1080 || r.out.length || r.plain > 60) { console.log('NOT RIGHT'); process.exitCode = 1 }
  await p.screenshot({ path: process.argv[3], fullPage: true }); await b.close() })()
