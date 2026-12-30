"""python3 table.py [FOLDER]: rows.json as the tables of the page and as a graph (graph.json).
With FOLDER, the texts of the pages, it first looks for each quotation there and stops when one is missing. Copyright 2026 Dinis Cruz. Apache 2.0."""
import json, pathlib, re, sys
H = pathlib.Path(__file__).parent; D = json.loads((H / "rows.json").read_text()); P = {s["id"]: s for s in json.loads((H.parent / "provenance.json").read_text())["sources"]}
clean = lambda t: re.sub(r"\s+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t).replace("`", "").replace("**", "")).replace(" ", " ")
quotes = [q for p in D["products"] for c in p["cells"].values() for q in c[1]] + [q for n in D["names_of_dinis"] for q in n["why"] + n["shows"]]
if len(sys.argv) > 1:
    for i, w in quotes:
        if clean(w) not in clean((pathlib.Path(sys.argv[1]) / f"{i}.txt").read_text()): sys.exit(f"not on the page {i}: {w}")
    print(f"<!-- {len(quotes)} quotations, each found on its page -->", file=sys.stderr)
F = {f["id"]: f for f in D["forms"]}; ref = lambda q: f'"{q[1]}" [[{q[0]}]({P[q[0]]["url"]})]'
print("| Product | Can it draw? | Can one click? | Files inside our picture? | Best form | If not |\n|---|---|---|---|---|---|")
for p in D["products"]: print(f"| **{p['name']}** | " + " | ".join(p["cells"][k][0].capitalize() for k in ("draws", "clicks", "opens")) + f" | {F[p['best']]['name']} | {F[p['then']]['name']} |")
for p in D["products"]:
    print(f"\n### {p['name']}\nVersion: {p['version']}.\n")
    for k, q in D["questions"].items():
        a, src, note = p["cells"][k]; print(f"- **{q}** " + " ".join(x for x in ("" if a == "read" else a.capitalize() + ".", "; ".join(map(ref, src)) + ("." if src else ""), note) if x))
    if "tried" in p: t = p["tried"]; print(f"- **Tried:** {t['what']}, {t['at']}. {t['result']}")
nodes = [{"id": f["id"], "kind": "form", "name": f["name"]} for f in D["forms"]] + [{"id": p["id"], "kind": "product", "name": p["name"], "version": p["version"]} for p in D["products"]] + [{"id": "can:" + k, "kind": "question", "name": q} for k, q in D["questions"].items() if k != "stops"] + [{"id": "page:" + i, "kind": "page", "url": s["url"], "read_at": s["read_at"]} for i, s in P.items()]
edges = [e for p in D["products"] for e in [{"from": p["id"], "to": p["best"], "rel": "best_form"}, {"from": p["id"], "to": p["then"], "rel": "next_form"}] + [{"from": p["id"], "to": "can:" + k, "rel": "answer", "answer": p["cells"][k][0], "sources": ["page:" + q[0] for q in p["cells"][k][1]]} for k in ("draws", "clicks", "opens")]]
for n in D["names_of_dinis"]:
    nodes.append({"id": n["means"], "kind": "product", "name": n["name"], "clear": n["clear"]}); edges.append({"from": n["means"], "to": n["best"], "rel": "best_form", "sources": ["page:" + q[0] for q in n["why"] + n["shows"]]})
ids = {n["id"] for n in nodes}; assert len(ids) == len(nodes) and all({e["from"], e["to"], *e.get("sources", [])} <= ids for e in edges)
(H.parent / "graph.json").write_text(json.dumps({"schema": "rm-106.graph/1", "nodes": nodes, "edges": edges}, indent=1, ensure_ascii=False) + "\n")
