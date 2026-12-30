"""python3 build.py makes ../correct.html, one file with all in it, from policy.json. Apache 2.0, no packages.
The encryption is the file of the contact form, as rm-33 has it: with another file the build stops."""
import hashlib, html, json, pathlib, sys
H = pathlib.Path(__file__).parent; E = html.escape
env = (H.parents[2] / "rm-33/work/src/envelope.js").read_bytes()
if hashlib.sha256(env).hexdigest() != "3dc1b02692b259e479d4277732b4de2cea39224d5e1d375064a2bb91ac344ca7": sys.exit("envelope.js is another file")
raw = (H / "policy.json").read_bytes(); d = json.loads(raw)
P = {"id": json.loads((H / "id.json").read_text())["id"], "sha256": hashlib.sha256(raw).hexdigest(), "rows": [{"capability": r["capability"], "asked": r["asked"]} for r in d["rows"]]}
OPT = [("want", "I want this", "asked for"), ("do_not_want", "Never", "not wanted"), ("unstated", "I can not say", "not said")]
rows = "".join(f'<fieldset><legend>{E(r["say"])}</legend><div>' + "".join(f'<label><input type="radio" name="{r["capability"]}" value="{v}"{" checked" if r["asked"] == a else ""}><span>{t}</span></label>' for v, t, a in OPT) + "</div><small>Our draft. Press an answer to make it yours.</small></fieldset>" for r in d["rows"])
nums = "".join(f'<div><b id="n-{k}"></b><span>{t}</span></div>' for k, t in (("it_can", "It can"), ("asked_for", "You want"), ("not_asked_for", "You did not ask for"), ("never", "Of these: never")))
page = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>What did you ask for? A design</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#FEFDF8;color:#1A1917;font:17px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}main{{max-width:640px;margin:auto;padding:20px 16px 60px}}h1{{font-size:28px;line-height:1.15;margin:.3em 0}}
fieldset{{border:0;border-top:2px solid #D8D5CD;margin:0;padding:14px 0}}legend{{font-weight:700;float:left;width:100%;padding:0 0 8px}}fieldset div{{clear:both;display:flex;flex-wrap:wrap;gap:8px}}label{{position:relative}}input{{position:absolute;opacity:0;width:100%;height:100%;margin:0}}label span{{display:block;border:2px solid #4A4845;border-radius:8px;padding:9px 14px;min-height:44px}}input:checked+span{{background:#1A1917;color:#FEFDF8;font-weight:700}}input:focus-visible+span{{outline:3px solid #1A5FB4;outline-offset:2px}}
small{{display:block;color:#4A4845;padding-top:6px;font-size:14px}}#n{{position:sticky;top:0;background:#FEFDF8;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:8px 0;border-bottom:2px solid #1A1917;z-index:1}}#n b{{display:block;font-size:24px;line-height:1.1}}#n span{{font-size:13px;line-height:1.2;display:block}}
button{{font:inherit;font-weight:700;border:2px solid #1A1917;border-radius:8px;background:#1A1917;color:#FEFDF8;padding:11px 20px;min-height:44px}}#c-copy{{background:none;color:#1A1917}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font-size:13px}}summary{{padding:10px 0;min-height:44px}}[hidden]{{display:none!important}}</style></head><body><main>
<p><b>A design. It sends nothing.</b></p><h1>{E(d["title"])}: what did you ask for?</h1><p>These are the {len(d["rows"])} things that it can do. The marked answers are our draft. Change what is not right.</p>
<div id="n" aria-live="off">{nums}</div><form id="c-form" data-contact="">{rows}
<p>We receive your answers, the counts above, which behaviour policy they are about, and the day. No name, no address, and nothing that you write. Please do not send it if you want to keep to yourself what your agent can do.</p>
<details id="c-see"><summary>See exactly what goes out</summary><pre id="c-what"></pre></details>
<p><button id="c-send">Send my answers</button> <button type="button" id="c-copy" hidden>Copy my answers</button></p><p id="c-status" role="status"></p><pre id="c-out" hidden></pre></form>
<section id="c-done" tabindex="-1" hidden><h2>Thank you</h2><p id="c-note">This is a design: your answers were encrypted to a key that is thrown away, and nothing left your browser.</p></section></main>
<script>const POLICY={json.dumps(P)}</script><script>{env.decode()}</script><script>{(H / "count.js").read_text()}</script><script>{(H / "page.js").read_text()}</script></body></html>
"""
(H.parent / "correct.html").write_text(page); print(len(page))
