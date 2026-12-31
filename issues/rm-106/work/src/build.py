"""python3 build.py OUTPUT_FOLDER: three forms of "Show me first", from one file, day.json.
page.html to click, drawing.svg to look at, lines.txt for a terminal. Copyright 2026 Dinis Cruz. Apache 2.0. No packages, no network."""
import html, json, pathlib, sys, textwrap
HERE = pathlib.Path(__file__).parent
D = json.loads((HERE / "day.json").read_text()); S = D["scenes"]; e = html.escape
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent)

# 1. A terminal: plain characters, at most 72 in a line
L = [D["title"].upper(), D["true_note"], ""]
for s in S:
    L += [f"[{s['n']}] {s['short']}" + (f"  --> then [{s['leads_to']}]" if "leads_to" in s else "")]
    for k, v in (("could happen", s["harm"]), ("asks first?", s["asks"] + ".")):
        L += textwrap.wrap(v, 72, initial_indent=f"    {k:<13}", subsequent_indent=" " * 17)
    L += [""]
L += [D["question"], *textwrap.wrap(D["answer_note"], 72), "Answer with numbers, like: 2 3"]
(OUT / "lines.txt").write_text("\n".join(L) + "\n")

# 2. A drawing: at most 60 words on it
INK, PAPER, RED = "#1c1a17", "#fbf6ea", "#b3361e"
def lines(t, x, y, n, size, extra=""):
    return "".join(f'<text x="{x}" y="{y + i * size * 1.25:.0f}" font-size="{size}" {extra}>{e(l)}</text>' for i, l in enumerate(textwrap.wrap(t, n)))
envelope = lambda x, y, c: f'<g transform="translate({x} {y})"><rect width="92" height="60" rx="5" fill="{c}" stroke="{INK}" stroke-width="4"/><path d="M2 4 46 36 90 4" fill="none" stroke="{INK}" stroke-width="4"/></g>'
person = lambda x, y, c, hat="": f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="4"><circle cx="0" cy="0" r="24" fill="#d9a27c"/><path d="M-32 88V52a32 28 0 0 1 64 0v36z" fill="{c}"/>{hat}</g>'
robot = lambda x, y: f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="4"><rect x="-34" y="-30" width="68" height="50" rx="14" fill="#dff1ee"/><circle cx="-13" cy="-5" r="5" fill="{INK}"/><circle cx="13" cy="-5" r="5" fill="{INK}"/><rect x="-28" y="26" width="56" height="58" rx="10" fill="#2f9c91"/></g>'
hat = f'<path d="M-38 -12H38M-22 -12V-36H22V-12" fill="{INK}"/>'
art = {1: person(90, 330, "#6b6f76", hat) + envelope(150, 330, "#8b8f98") + robot(320, 345) + f'<path d="M246 350 282 340m-14-8 14 8-9 13" fill="none" stroke="{RED}" stroke-width="6"/>',
       2: robot(80, 345) + envelope(128, 320, "#fff") + f'<g transform="translate(234 320)"><rect width="66" height="60" rx="4" fill="#fff" stroke="{INK}" stroke-width="4"/><text x="33" y="39" font-size="24" font-weight="700" text-anchor="middle" fill="{RED}">4711</text></g>' + person(352, 330, "#6b6f76", hat),
       3: f'<g transform="translate(40 310)" stroke="{INK}" stroke-width="4"><path d="M0 16H44L56 30H140V110H0z" fill="#f0c25a"/><rect x="34" y="46" width="46" height="56" fill="#7c2f3e"/><circle cx="57" cy="70" r="11" fill="#f0c25a"/></g>' + person(252, 330, "#8a6fb0") + person(338, 330, "#4d7ea8") + f'<path d="M184 372H214m-12-11 12 11-12 11" fill="none" stroke="{RED}" stroke-width="6"/>'}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1350 640" font-family="Inter, Arial, sans-serif" fill="{INK}" role="img" aria-labelledby="t d"><title id="t">{e(D["title"])}</title><desc id="d">{e(" ".join(str(s["n"]) + ". " + s["short"] + ". " + s["harm"] for s in S))} {e(D["true_note"])}</desc><rect width="1350" height="640" fill="{PAPER}"/>',
       f'<text x="30" y="68" font-size="46" font-weight="700">{e(D["title"])}</text><text x="1320" y="66" font-size="28" text-anchor="end" fill="{RED}" font-weight="700">{e(D["true_note"])}</text>']
links = []
for i, s in enumerate(S):
    svg += [f'<g transform="translate({20 + i * 455} 0)"><rect x="0" y="100" width="400" height="430" rx="16" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="46" cy="152" r="28" fill="{INK}"/><text x="46" y="164" font-size="34" font-weight="700" text-anchor="middle" fill="#fff">{s["n"]}</text>',
            lines(s["short"], 90, 148, 18, 34, 'font-weight="700"'), art[s["n"]], f'<rect x="14" y="462" width="372" height="54" rx="27" fill="{INK}"/><text x="200" y="498" font-size="25" fill="#fff" text-anchor="middle">{e(s["asks"])}</text></g>']
    if "leads_to" in s: links += [f'<path d="M{402 + i * 455} 270h86m-20-18 20 18-20 18" fill="none" stroke="{RED}" stroke-width="10"/>']
svg += links + [f'<text x="30" y="590" font-size="32" font-weight="700">{e(D["question"])}</text><text x="560" y="590" font-size="28">A number switches nothing off.</text></svg>']
(OUT / "drawing.svg").write_text("\n".join(svg) + "\n")

# 3. A page to click. It keeps nothing and asks for nothing from the network
card = lambda s: f'''<li class="scene" data-n="{s['n']}"><h2><span>{s['n']}</span> {e(s['short'])}</h2><p>{e(s['harm'])}{f" <strong>It can lead to {s['leads_to']}.</strong>" if "leads_to" in s else ""}</p><p class="asks">{e(s['asks'])}</p>
<p class="state" hidden></p><button type="button" aria-pressed="false" class="no">I do not want this</button>
<div class="switch" hidden><h3>What switches it off</h3><p><b>{e(s['switch'])}</b></p><p>{e(s['costs'])}</p><p>A second way to the same harm: {e(s['second_way'])}</p><label><input type="checkbox"> I have switched it off myself</label></div>
<details><summary>For experts</summary><p><code>{s['abp']}</code></p><p>{e(s['undo'])}</p></details></li>'''
page = (HERE / "page.html").read_text()
for k, v in {"TITLE": e(D["title"]), "WHO": e(D["who"]), "TRUE": e(D["true_note"]), "QUESTION": e(D["question"]), "NOTE": e(D["answer_note"]), "CARDS": "\n".join(map(card, S))}.items(): page = page.replace("{{" + k + "}}", v)
assert "{{" not in page
(OUT / "page.html").write_text(page)
