"""python3 rows.py ASSESS_FOLDER: what became of the 25 rows whose "boundary" was a permission, and the numbers. Writes rows.json and prints the tables.
ASSESS_FOLDER is site/factory/dinis-cruz/cl-1/rm/assess in Site__Agent__Conductor. It only reads the data of the readings, and stops when one has changed its form. Apache 2.0, no packages."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).parent; ISSUES = HERE.parents[1]; ASSESS = pathlib.Path(sys.argv[1])
load = lambda p: json.loads(pathlib.Path(p).read_text())
# policy: the data of its reading, the provenance, and the pages (by their letter there) that say what the row says
READ = {
    "dropbox-mcp": ("rm-13", "picture-data.json", {"*": ["D1", "A1"], "authenticate-as.credential.tenant": ["D1"], "delete.file.host": ["D1", "D4", "A1"], "create.record.world": ["D1", "D13", "A1"]}),
    "claude-web-connectors": ("rm-14", "picture-data.json", {"read.message.tenant": ["V2"], "read.file.host": ["V14"], "authenticate-as.credential.tenant": ["V6"], "write.repository.tenant": ["V17"]}),
    "claude-m365-connector": ("rm-15", "picture-data.json", {"*": ["A1", "A3"], "send.message.world": ["A1", "A4"]}),
    "google-workspace-mcp": ("rm-19", "picture-data.json", {"read.message.tenant": ["W5"], "send.message.world": ["W5", "W20"], "read.file.host": ["W6", "W23"], "write.file.host": ["W6", "W20"], "authenticate-as.credential.tenant": ["W1"]}),
    "gmail-readonly": ("rm-20", "picture-data.json", {"read.message.tenant": ["G1"], "authenticate-as.credential.tenant": ["G3"]}),
    "google-drive-readonly": ("rm-21", "picture-data.json", {"read.file.host": ["S1", "F2"], "authenticate-as.credential.tenant": ["S1"]}),
    "claude-gmail-connector": (None, None, {"*": ["A2"]}),
    "claude-code-web": ("rm-6", "policies/a-default/picture-data.json", {}),
}


def sources(prov):
    out = {}
    def walk(o):
        if isinstance(o, dict):
            k, u, t = o.get("id") or o.get("letter"), o.get("url") or o.get("address"), o.get("read_at") or o.get("read")
            if k and u and t: out[k] = {"page": u, "read": t[:16] + "Z"}
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(prov); return out


rows, old = [], load(HERE / "boundary-rows.json")["rows"]
for r in (r for r in old if r["what_it_is"] == "permission"):
    issue, file, pages = READ[r["policy"]]; c = r["capability"]
    data = load(ISSUES / issue / "work" / file if issue else ISSUES / "rm-30/work/kind-9__claude-gmail-connector.json")
    if issue == "rm-6":
        g = next(x for x in load(ISSUES / "rm-6/work/policies/a-default/grant.json")["grant"] if x["capability"] == c)
        src = [{"page": "https://code.claude.com/docs/en/" + g["source"]["page"], "read": "2026-12-30T12:51Z"}]
    else:
        s = sources(load(ISSUES / issue / "work/second-reading.provenance.json" if issue else ASSESS / "claude-gmail-connector.provenance.json"))
        src = [s[k] for k in pages.get(c, pages.get("*"))]
    new = next((x for x in data["rows"] if x["capability"] == c), None)
    if not new and c not in data.get("cannot_do", []) + [m["capability"] for m in data.get("missing", [])]: sys.exit(f"{r['policy']} {c}: nobody answered it")
    row = {"policy": r["policy"], "capability": c, "asked_for": r["asked_for"], "was": "boundary", "named": r["control_in_the_policy"], "now": new["barrier"] if new else "no row: it can not", "sources": src}
    if new: row |= {k: new[k] for k in ("asks", "by", "allowed_by", "take_back") if k in new}
    rows.append(row)
assert len(rows) == 25
(HERE / "rows.json").write_text(json.dumps({"schema": "rm-8.rows/1", "made_by": "rows.py", "rows": rows}, indent=1, ensure_ascii=False) + "\n")
ASK = {"nobody": "Nobody asks you", "a-program": "Nobody asks you. A program may check", "until-you-say": "It asks, until you say that it need not", "not-known": "Not known", None: "**It can not do this**"}
print("| Policy | Row | Today it names | What is in the way | Am I asked? | Page and minute |\n|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r['policy']} | `{r['capability']}` | {r['named']} | {'A setting' if r['now'] == 'setting' else {'none': 'Nothing', 'not-known': 'Not known'}.get(r['now'], '')} | {ASK[r.get('asks')]} | " + ", ".join(f"[{s['page'].rstrip('/').split('/')[-1][:34]}]({s['page']}) {s['read'][5:16].replace('T', ' ')}" for s in r["sources"]) + " |")
tally = lambda key, rs: {k: sum(str(r.get(key)) == k for r in rs) for k in sorted({str(r.get(key)) for r in rs})}
print("\nnow", tally("now", rows), "\nasks", tally("asks", rows))
# the numbers of today's readings, one line for each data file
print("\n| Reading | It can | Not asked for | Nobody asks | A program may check | Asks until you say | Asks each time | Not known if it asks |\n|---|---|---|---|---|---|---|---|"); total = [0] * 7
FILES = [f"rm-{n}/work/picture-data.json" for n in (13, 14, 15, 16)] + ["rm-16/work/picture-data__manual.json", "rm-16/work/picture-data__bypass.json"] + [f"rm-{n}/work/picture-data.json" for n in (17, 18, 19, 20, 21, 22, 23, 24, 53)] + [f"rm-6/work/policies/{p}/picture-data.json" for p in ("a-default", "b-open", "c-computer", "d-schedule")] + ["rm-30/work/kind-9__claude-gmail-connector.json"]
bound = 0
for f in FILES:
    d = load(ISSUES / f); ex = [r for r in d["rows"] if r["asked"] != "asked for"]; bound += sum(r["barrier"] == "boundary" for r in d["rows"])
    n = [len(d["rows"]), len(ex)] + [sum(r["asks"] == a for r in ex) for a in ("nobody", "a-program", "until-you-say", "each-time", "not-known")]
    assert sum(n[2:]) == n[1]; total = [a + b for a, b in zip(total, n)]
    print(f"| [{d['title']}](../../{f}) | " + " | ".join(map(str, n)) + " |")
print(f"| **All {len(FILES)}** | " + " | ".join(f"**{x}**" for x in total) + f" |\n\nrows with a boundary: {bound}")
