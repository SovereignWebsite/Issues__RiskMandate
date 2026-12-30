/* node test.cjs AXE.min.js: the three forms, in Chromium. Copyright 2026 Dinis Cruz. Apache 2.0. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), W = path.join(__dirname, '..')
const day = JSON.parse(fs.readFileSync(path.join(__dirname, 'day.json'))); let n = 0
const ok = (v, what) => { n++; if (!v) { console.log('NOT RIGHT: ' + what); process.exitCode = 1 } }
;(async () => {
  const txt = fs.readFileSync(W + '/lines.txt', 'utf8'), svg = fs.readFileSync(W + '/drawing.svg', 'utf8'), flat = s => s.replace(/\s+/g, ' ')
  ok(/^[\x0a\x20-\x7e]*$/.test(txt), 'plain characters only'); ok(txt.split('\n').every(l => l.length <= 72), '72 in a line')
  for (const s of day.scenes) { ok(flat(txt).includes(s.harm) && flat(txt).includes(s.short) && flat(txt).includes(s.asks), 'text ' + s.n) }
  ok(flat(txt).includes(day.true_note) && flat(txt).includes(day.answer_note), 'text says it')
  const b = await chromium.launch(), log = [], req = []
  const p = await b.newPage(); p.on('console', m => log.push(m.text())); p.on('pageerror', e => log.push(String(e))); p.on('request', r => req.push(r.url()))
  for (const w of [320, 390, 1280]) {
    await p.setViewportSize({ width: w, height: 800 }); await p.goto('file://' + W + '/page.html')
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'no sideways scroll ' + w)
    ok((await p.textContent('#say')).includes('not a yes'), 'no answer is not a yes')
    const s = i => p.locator(`.scene[data-n="${i}"]`)
    await s(2).locator('.no').focus(); await p.keyboard.press('Space')
    ok((await s(2).locator('.state').textContent()) === 'Promised, still possible.', 'a promise is a promise'); ok(!(await s(2).evaluate(e => e.classList.contains('off'))), 'no line through a promise')
    ok((await p.textContent('#say')).includes('I do not want 2. Still possible'), 'words 2')
    await s(2).locator('input').check(); ok(await s(2).evaluate(e => e.classList.contains('off')), 'line after the switch'); ok((await s(2).locator('.state').textContent()).includes('can not check'), 'the page can not check')
    await s(3).locator('.no').click(); ok((await p.textContent('#say')) === 'I do not want 3. Still possible: tell me the way to the switch for 3 first, and wait.\nI have switched off 2.', 'both')
    for (const d of await p.locator('summary').all()) await d.click()
    await p.addScriptTag({ path: process.argv[2] }); const r = await p.evaluate(() => axe.run()); ok(!r.violations.length, 'axe ' + w + ' ' + r.violations.map(v => v.id)); 
    ok(await p.evaluate(() => [...document.querySelectorAll('button,label,summary')].filter(e => e.offsetParent).every(e => e.getBoundingClientRect().height >= 44)), '44 pixels')
    await s(2).locator('.no').click(); ok(!(await s(2).locator('input').isChecked()), 'taken back'); 
    if (w === 390 || w === 1280) await p.screenshot({ path: process.env.SHOTS + `/page-${w}.png`, fullPage: true })
  }
  ok(req.every(u => u.startsWith('file:')), 'no request'); ok(!log.length, 'console ' + log); ok(await p.evaluate(() => { try { return !localStorage.length && !document.cookie } catch { return true } }), 'nothing kept')
  await p.setViewportSize({ width: 1350, height: 640 }); await p.setContent('<style>body{margin:0}</style>' + svg)
  const words = await p.evaluate(() => [...document.querySelectorAll('svg text')].map(t => t.textContent).join(' ').split(/\s+/).length); ok(words <= 60, words + ' words'); console.log('words on the drawing', words)
  ok(await p.evaluate(() => { const T = [...document.querySelectorAll('svg text')].map(t => t.getBoundingClientRect()); return T.every(r => r.left >= 0 && r.right <= 1350) && T.every((a, i) => T.every((c, j) => i >= j || a.right <= c.left || c.right <= a.left || a.bottom <= c.top + 6 || c.bottom <= a.top + 6)) }), 'no word over another')
  await p.screenshot({ path: process.env.SHOTS + '/drawing.png' }); console.log(n + ' checks', b.version()); await b.close()
})()
