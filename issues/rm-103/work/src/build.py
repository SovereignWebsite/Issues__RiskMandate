#!/usr/bin/env python3
"""Makes the drawings of rm-103. python3 build.py <riskmandate-starter.png>.  Apache 2.0.
The words of the key are read from the starter picture. Another picture stops the build until its SHA-256 is written here."""
import base64, hashlib, html, json, pathlib, sys, zipfile
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text()
SHA = "8fa792e0cf0308900a1ebcda51f5b2d7555df5d902ec75d71886ca574248423a"
b = pathlib.Path(sys.argv[1]).read_bytes(); got = hashlib.sha256(b).hexdigest()
if got != SHA: sys.exit("another picture: " + got)
sets = json.loads(zipfile.ZipFile(sys.argv[1]).read("templates/tool-sets.json"))["sets"]
r = next(r for s in sets for r in s["rows"] if r["id"] == "mail.send")
KEY = {"id": r["id"], "can": r["can"], "risk": r["could_happen"], "stop": r["to_stop_it"], "undo": r["undo"]}
mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode()
js = lambda n, v: f"const {n}=" + json.dumps(v, ensure_ascii=False).replace("</", "<\\/") + "\n"
P = {
 "a": ("a-thread", "Follow one key", "Your agent can send mail in your name. This is what happens to that one line, from your app to your next chat.", "A, a thread", "You scroll, and the gold line goes with you. When you change your answer or the switch, all that comes after it changes."),
}
for k, (name, title, lead, form, why) in P.items():
    if not (H / (k + ".js")).exists(): continue
    f = H.parent / (name + ".html"); f.write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta http-equiv="content-security-policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; form-action 'none'; base-uri 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}. RiskMandate, a drawing</title><meta name="description" content="A drawing for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T(k + ".css")}.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}</style></head><body>
<header class="top"><div class="w"><span class="brand"><img src="{mark}" alt="" width="26" height="26">RiskMandate</span></div></header>
<main class="w"><div class="hero"><h1>{title}</h1><p class="lead">{lead}</p></div><div id="app"></div><noscript><p>This drawing needs JavaScript.</p></noscript></main>
<footer class="note"><div class="w"><p><b>Drawing {form}. Not live.</b> {why}</p><p>The mail helper, the mail and the chat are made up, and your app looks different. A real agent can answer in another way. The words of the key are from the starter picture, 8fa792e0. Nothing that you press is sent or kept. Code Apache 2.0, the rest CC BY 4.0.</p></div></footer>
<script>{{
{js("KEY", KEY)}{T("core.js")}{T(k + ".js")}}}</script></body></html>
"""); print(f.name, f.stat().st_size)
