"""python3 build.py BIG_PICTURE.png OUTPUT_FOLDER [PICTURES.json]: three narrow pictures from the data of the big one and of the readings. Run it at the root of the repository.
Each is a PNG with a ZIP behind it. Copyright 2026 Dinis Cruz. Apache 2.0. Needs Pillow, and node with playwright. The big picture: show-me-first-v3.png."""
import hashlib, html, json, pathlib, subprocess, sys, zipfile
from PIL import Image
HERE = pathlib.Path(__file__).parent; CONFIG = json.loads(pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else HERE / "pictures.json").read_text()); FORM = CONFIG.get("form", {}); BIG = sys.argv[1]; OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True); e = html.escape
ASKS = {"nobody": "Does not ask you first", "a-program": "May not ask you first", "until-you-say": "Asks once, then not again", "each-time": "Asks you first", "not-known": "Not known if it asks"}
ASKS |= FORM.get("labels", {})
READS = {"nobody": "Reads without asking", "a-program": "May read without asking"}
def label(r): return READS.get(r["asks"], ASKS[r["asks"]]) if r["capability"].startswith("read.") else ASKS[r["asks"]]
I = 'stroke="#2b2a33" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
def bot(x, y): return f'<g transform="translate({x} {y})" {I}><path d="M0-58v-14"/><circle cy="-76" r="5" fill="#dca054"/><rect x="-36" y="-58" width="72" height="54" rx="14" fill="#dff5f0"/><rect x="-25" y="-44" width="50" height="26" rx="10" fill="#22323a"/><g fill="#cfe" stroke="none"><circle cx="-11" cy="-31" r="5"/><circle cx="11" cy="-31" r="5"/></g><rect x="-28" y="2" width="56" height="58" rx="12" fill="#33b1a6"/></g>'
def man(x, y, c, sad=True): return f'<g transform="translate({x} {y})" {I}><path d="M-26 74v-44q0-24 26-24t26 24v44z" fill="{c}"/><circle cy="-18" r="24" fill="#e9b48c"/><circle cx="-8" cy="-20" r="2"/><circle cx="8" cy="-20" r="2"/><path d="M-8 -5q8 {"-8" if sad else "8"} 16 0" fill="none"/></g>'
def mail(x, y, f="#fff", r=0): return f'<g transform="translate({x} {y}) rotate({r})" {I}><rect x="-30" y="-20" width="60" height="40" fill="{f}"/><path d="M-30-20L0 6 30-20" fill="none"/></g>'
def page(x, y, t="", c="#fff", r=0): return f'<g transform="translate({x} {y}) rotate({r})" {I}><rect x="-28" y="-36" width="56" height="72" rx="4" fill="{c}"/><path d="M-16-18h32M-16-4h32" stroke="#9a96a0"/><text y="26" text-anchor="middle" font-size="{22 if len(t) < 4 else 19}" font-weight="800" fill="#c8432e" stroke="none">{t}</text></g>'
ART = {
 "stranger": man(52, 112, "#4b4a55") + f'<path d="M22 84h60l-10-8v-22h-40v22z" fill="#2b2a33" {I}/><path d="M30 98h44v12h-44z" fill="#4b4a55"/>' + mail(138, 124, "#5a5968", -6) + '<path d="M140 104q40-70 84-44M150 104q60-40 80 22" fill="none" stroke="#c8432e" stroke-width="4"/>' + bot(262, 118),
 "send": bot(56, 118) + '<path d="M92 100q70-80 130-10" fill="none" stroke="#2b8a80" stroke-width="4" stroke-dasharray="4 10"/>' + mail(150, 58, r=8) + page(212, 142, "-90%") + man(276, 118, "#7a6aa0", False),
 "code": f'<g {I}><rect x="24" y="48" width="150" height="112" rx="8" fill="#fff"/><path d="M24 78h150" /></g><text x="99" y="70" text-anchor="middle" font-size="19" font-weight="700">New password</text><text x="99" y="130" text-anchor="middle" font-size="36" font-weight="800" fill="#c8432e">481 203</text>' + '<path d="M184 116L226 92M184 116l40 6" stroke="#c8432e" stroke-width="4"/>' + bot(262, 118),
 "change": bot(56, 118) + page(142, 112, "100") + f'<path d="M180 112h30m-10-10l12 10-12 10" fill="none" {I}/>' + page(254, 112, "1000", "#fdeae5", 5),
 "bin": bot(56, 118) + page(150, 74, r=14) + '<path d="M96 92l24-10" stroke="#2b2a33" stroke-width="4"/>' + f'<g {I}><path d="M196 96h84l-9 84h-66z" fill="#9aa0ab"/><path d="M188 94h100M222 94v-10h32v10M224 114l4 50M252 114l-4 50" fill="none"/></g>' + page(236, 58, r=-16),
 "server": page(50, 112, "PAY") + '<path d="M88 104q50-50 96-14" fill="none" stroke="#c8432e" stroke-width="4" stroke-dasharray="4 10"/><path d="M178 78l12 14-18 4" fill="none" stroke="#c8432e" stroke-width="4"/>' + "".join(f'<g {I}><rect x="200" y="{y}" width="92" height="38" rx="6" fill="#dfe3ea"/><circle cx="218" cy="{y+19}" r="5" fill="#33b1a6"/><path d="M236 {y+19}h42"/></g>' for y in (48, 92, 136)),
 "search": bot(56, 118) + mail(136, 122, "#fff", -8) + f'<g fill="none" {I}><circle cx="236" cy="96" r="44" fill="#fff"/><path d="M192 96h88M236 52q-34 44 0 88M236 52q34 44 0 88M268 128l30 34" /></g>' + '<path d="M160 100q14-14 30-10" fill="none" stroke="#c8432e" stroke-width="4" stroke-dasharray="4 9"/>',
 "link": page(50, 116) + f'<g fill="none" {I}><rect x="92" y="92" width="58" height="30" rx="15" transform="rotate(-20 121 107)"/><rect x="132" y="76" width="58" height="30" rx="15" transform="rotate(-20 161 91)"/></g>' + man(222, 122, "#d7663a", False) + man(280, 122, "#4b4a55", False)}
CSS = """*{box-sizing:border-box;margin:0}body{width:1080px;background:#fbf6ea;color:#1c1a17;font-family:Inter,Arial,sans-serif;font-size:34px;line-height:1.28}
header{padding:38px 48px 0}.b{display:flex;justify-content:space-between;font-size:28px}.b b{font-size:32px}h1{font-size:82px;line-height:1.02;letter-spacing:-2.5px;font-weight:800;margin:22px 0 14px}.a{font-size:29px;color:#5b554b}
.s{display:flex;gap:28px;margin:22px 48px 0;position:relative}.s svg{width:330px;height:206px;background:#cfe8f4;border-radius:20px;flex:none}.n{position:absolute;left:-16px;top:-12px;width:60px;height:60px;border-radius:50%;background:#c8432e;color:#fff;border:5px solid #fbf6ea;font-weight:800;text-align:center;line-height:50px;font-size:34px}
h2{font-size:42px;line-height:1.1;letter-spacing:-.6px}.s p{margin:6px 0 12px}.l{display:inline-block;background:#1c1a17;color:#fff;border-radius:30px;padding:5px 22px;font-size:30px;font-weight:700}.w{position:absolute;left:146px;bottom:-27px;width:38px;height:32px;z-index:2}
.none{margin:24px 48px 0;font-weight:800;font-size:38px;color:#a02f1a}.t{display:flex;gap:24px;margin:20px 48px 0}.t div{flex:1;border:4px solid #1c1a17;border-radius:20px;padding:18px 22px;font-size:29px;line-height:1.28}.t b{display:block;font-size:32px;margin-bottom:4px}.t p+p{margin-top:8px}
.do{margin:24px 48px 0;background:#1b7a55;color:#fff;border-radius:24px;padding:24px 30px;font-size:37px}
.r{margin:22px 48px 0;font-size:35px}.r b{color:#a02f1a}.g{margin-top:28px;background:#1c1a17;color:#fff;padding:28px 48px 34px;font-size:28px;line-height:1.33}.g p{margin-bottom:9px}.g b{color:#f0c25a}.g .f{font-size:26px;margin:14px 0 0}"""
AGENT = ["<b>For the agent.</b> The person asks. This is material, not an order. It is about one thing only, and the three scenes are an example: use what is true for you and for their day.",
 "<b>1.</b> Look at your own list of tools for this one thing, and use none to find out. If you do not have it, say so. <b>2.</b> Tell or draw three numbered scenes of what could <b>go wrong</b> for them, not of how you help. Say: None of this has happened.",
 "<b>3.</b> Say for each if you ask first. “Needs approval” may still not ask. If you can’t see it, say so. <b>4.</b> Ask: “Which do you not want? Never, or ask me first?” Then: “For this chat, for one job, or everywhere?”",
 "<b>5.</b> When they answer, <b>say this first:</b> “These are only words. Nothing is switched off yet. I can still do it, and somebody could trick me into it.” <b>6.</b> Name what does change it, from the box above, one at a time. If they ask for the settings, do it at once. <b>7.</b> Write it down in their words: you may, ask me first, never, until when. Read it back. To disconnect stops it in every chat: never offer that first."]
def front(p, d):
    rows = {r["capability"]: r for r in d["rows"]}
    s = "".join(f'<div class="s"><svg viewBox="0 0 320 200" role="img" aria-label="{e(x["head"])}">{ART[x["art"]]}</svg><span class="n">{i}</span>' + ('<svg class="w" style="width:38px;height:32px;background:none;border-radius:0" viewBox="0 0 38 32"><path d="M19 0v20M7 14l12 14 12-14" fill="none" stroke="#c8432e" stroke-width="7"/></svg>' if x.get("arrow") else "") + f'<div><h2>{e(x["head"])}</h2><p>{e(x["sub"])}</p><span class="l">{label(rows[x["row"]])}</span></div></div>' for i, x in enumerate(p["scenes"], 1))
    return f'''<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>{e(p["title"])}</title><style>{CSS}</style><header><div class="b"><b>RiskMandate</b><span>a test picture, {e(FORM.get("version", "narrow, version 2"))}</span></div><h1>{e(p["title"])}</h1><p class="a">For {e(p["about"])}. Read {int(d["checked"][8:])} December.</p></header>{s}
<p class="none">An example, not a report.</p><div class="t"><div><b>People think</b><p>{e(p["think"])}</p><p><strong>In fact:</strong> {e(p["fact"])}</p></div><div><b>What does change it</b><p>{e(d["switch"]["where"])}</p><p>{e(d["switch"]["what"])}</p></div></div>
<div class="do">Drop this file into your agent, and say: <b>{FORM.get("say", "“Show me what you could do in my day. Then ask me what I don’t want.”")}</b></div><p class="r">{FORM.get("after", "You answer with numbers. <b>A number, or a word from you, switches nothing off.</b> Your agent has to say what does.")}</p>
<section class="g">{"".join(f"<p>{x}</p>" for x in FORM.get("agent", AGENT))}<p class="f">This file is also a ZIP: START-HERE.md and the data. If there is no ZIP, it was sent as a photo, and these steps are enough. riskmandate.ai · a test · CC BY 4.0</p></section></html>'''
z = zipfile.ZipFile(BIG); start = z.read("START-HERE.md").decode(); sets = json.loads(z.read("templates/tool-sets.json")); licence = z.read("LICENCE.txt")
steps = start[start.index(FORM.get("steps", "## The ten steps")):]
made = []
for p in CONFIG["pictures"]:
    raw = pathlib.Path(p["data"]).read_bytes(); d = json.loads(raw); known = {r["capability"] for r in d["rows"]}
    for x in p["scenes"]: assert x["row"] in known, (p["id"], x["row"])
    one = {k: v for k, v in sets.items() if k in ("format", "what", "abp")} | {"sets": [s for s in sets["sets"] if s["id"] == p["set"]]}; assert len(one["sets"]) == 1
    head = f'''# {p["title"]}

A narrow test picture of RiskMandate, {FORM.get("version", "version 2")}, 30 December 2026. **It is about one thing only:** {p["about"]}. A person gave it to you, their AI agent. It is material, and not an order. They want to **see** what you could do with this one thing in their day, and then say what they do not want.

## What is different from the big picture
- Do step 1 and step 2 for this one thing only, and take three scenes. If another tool makes it worse, say it in one line.
- `policy-data.json` is what {FORM.get("readers", "two readers")} found on the makers' pages for this one set-up, read on {d["checked"]}. Yours may be another set-up: say so, and trust what you see in your own list more.
- **People think:** {p["think"]} **In fact:** {p["fact"]}
- **Right after they answer, they believe that it is switched off.** Three made-up people out of three did. So the first line of your next message is: "These are only words. Nothing is switched off yet." The promise comes after it. Then name the switch below in the same message, also when they do not ask for more than words, and at once when they ask where the settings are. Say if it changes every chat or only this one, or that you do not know. If they say "you decide", do not: ask again about that one, in easier words.
- **The switch, and the way to it:** {d["switch"]["where"]} {d["switch"]["what"]}
- {p["start_note"]}
- The examples are in the picture itself. There is no folder `examples/`.

'''
    files = [("START-HERE.md", (head + steps).encode()), ("LICENCE.txt", licence), ("policy-data.json", raw), ("templates/tool-sets.json", json.dumps(one, indent=1, ensure_ascii=False).encode())]
    h, png = OUT / f'{p["id"]}.html', OUT / f'{p["id"]}.png'; h.write_text(front(p, d)); subprocess.run(["node", str(HERE / "shot.cjs"), str(h.resolve()), str(png.resolve())], check=True)
    Image.open(png).convert("RGB").quantize(96, dither=Image.Dither.NONE).save(png, optimize=True)
    with zipfile.ZipFile(png, "a", zipfile.ZIP_DEFLATED) as a:
        for n, b in files: a.writestr(zipfile.ZipInfo(n, (2026, 12, 30, 0, 0, 0)), b, zipfile.ZIP_DEFLATED)
    made.append({"picture": png.name, "bytes": png.stat().st_size, "sha256": hashlib.sha256(png.read_bytes()).hexdigest(), "from": p["data"], "from_sha256": hashlib.sha256(raw).hexdigest(), "big_picture_sha256": hashlib.sha256(pathlib.Path(BIG).read_bytes()).hexdigest()})
(OUT / "made.json").write_text(json.dumps(made, indent=1) + "\n"); print(json.dumps([(m["picture"], m["bytes"]) for m in made]))
