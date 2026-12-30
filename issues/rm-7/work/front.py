"""Draws the front of a picture.abp/1 (issues/rm-30/work/kind-9.md) as one HTML page: python3 front.py DATA > front.html
A sketch, to show how "not known" reads. The real picture is made by rm-30. Copyright 2026 Dinis Cruz. Apache 2.0. No packages."""
import html, json, sys

E = html.escape
ASKS = {"nobody": "Nobody asks you.", "a-program": "Nobody asks you. A program checks, and can refuse.", "until-you-say": "It asks you, until you say that it need not.", "each-time": "It asks you each time.", "not-known": "If it asks you: not known."}
d = json.load(open(sys.argv[1]))
unknown, cannot = d.get("not_known", []), d.get("cannot", [])
asked = [r for r in d["rows"] if r["asked"] == "asked for"]
rest = [r for r in d["rows"] if r["asked"] != "asked for"]
n = lambda k: f"{k} thing" + ("" if k == 1 else "s")
boxes = [(str(23 - len(unknown)) + " of 23", "We have an answer"), (str(len(unknown)), "No answer. This is not a no"), (str(len(d["rows"])), "It can"), (str(len(asked)), "Of these, asked for")]
# A 0 is a claim about all 23. It is drawn only when each of them has an answer.
if rest or not unknown:
    boxes.append((str(len(rest)), "Of these, not asked for"))
rows = lambda rs: "".join(f'<li><b>{E(r["say"])}</b><span>{E(ASKS[r["asks"]])}{" " + E(r["by"]) + "." if "by" in r else ""}</span></li>' for r in rs)
body = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in boxes)
out = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>{E(d["title"])}: a sketch of the front</title><style>
*{{box-sizing:border-box;margin:0}}body{{max-width:1080px;margin:auto;background:#FEFDF8;color:#1A1917;font:clamp(16px,3.2vw,34px)/1.35 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
header,footer{{background:#0D0D0C;color:#F7F6F2;padding:.8em 1.6em}}header{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.3em 1em;font-weight:700}}main{{padding:1.2em 1.6em}}h1{{font-size:1.2em;color:#4A4845}}.trial{{font-size:1.2em;font-weight:800}}
.big{{font-size:2.1em;line-height:1.08;font-weight:800;margin:.4em 0}}.to{{border:3px solid #0D0D0C;border-radius:.5em;padding:.7em .9em;margin:1em 0}}.n{{display:grid;grid-template-columns:repeat(2,1fr);gap:.5em;margin:1em 0}}.n div{{border:2px solid #4A4845;border-radius:.4em;padding:.4em .7em}}.n b{{display:block;font-size:1.7em;line-height:1.15}}
h2{{font-size:1.15em;margin:1.1em 0 .2em}}ul{{list-style:none;padding:0}}li{{border-top:2px solid #D8D5CD;padding:.4em 0}}li b,li span{{display:block}}.s{{font-size:.8em;color:#4A4845;overflow-wrap:anywhere}}footer{{font-size:.8em}}</style></head><body>
<header><span>AGENT BEHAVIOUR POLICY</span><span>As at {E(d["as_at"])}</span></header><main><p class="trial">{E(d["status"].upper())}</p><h1>{E(d["title"])}</h1><p class="s">{E(d["shape"])}</p>
<p class="big">{E(d["headline"])}</p><p>{E(d.get("sentence", ""))}</p><p class="to"><b>To change that:</b> {E(d["switch"]["where"])} {E(d["switch"]["what"])}</p><div class="n">{body}</div>"""
if rest:
    out += f"<h2>It can, and nobody asked for it</h2><ul>{rows(rest)}</ul>"
if asked:
    out += f"<h2>It can, and it was asked for</h2><ul>{rows(asked)}</ul>"
if cannot:
    out += "<h2>It can not, in this set-up</h2><ul>" + "".join(f'<li><b>{E(c["say"])}</b><span>{E(c["by"])}</span></li>' for c in cannot) + "</ul>"
if unknown:
    out += f'<h2>Not known: {n(len(unknown))}</h2><ul>' + "".join(f"<li>{E(x)}</li>" for x in d.get("open", [])) + f'</ul><p class="s">{E(", ".join(unknown))}</p>'
seen = [r for r in d["rows"] if r["evidence"] in ("measured", "observed")]
out += f'<h2>How we know</h2><p>{len(seen)} of {n(len(d["rows"]))} seen on the thing itself.</p></main><footer>The full record: {E(d["source"])}<br>This describes. It stops nothing by itself.</footer></body></html>'
print(out)
