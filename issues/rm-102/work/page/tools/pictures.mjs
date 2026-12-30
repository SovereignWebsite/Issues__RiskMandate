// The two pictures are not in this repository: one is over its limit of 300 KB for a file. node pictures.mjs <a folder that has them>: takes each one into www/pictures/, and only
// when it is the one that config.mjs names, by its whole SHA-256. They are in SovereignWebsite/Site__Agent__Conductor, site/factory/dinis-cruz/cl-1/rm/try/. Apache 2.0.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { join } from 'node:path'
import { PICTURES } from '../www/app/config.mjs'
const to = join(import.meta.dirname, '../www/pictures'); mkdirSync(to, { recursive: true })
for (const p of PICTURES) { const b = readFileSync(join(process.argv[2], p.file)), h = createHash('sha256').update(b).digest('hex'); if (h !== p.sha256) throw new Error(`${p.file} is another one: ${h}`); writeFileSync(join(to, p.file), b); console.log(p.file, b.length, 'bytes') }
