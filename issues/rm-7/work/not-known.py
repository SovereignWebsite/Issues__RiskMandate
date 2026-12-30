"""Says what a behaviour policy does not say.
python3 not-known.py count FOLDER          for each FOLDER/<name>/grant.json and mandate.json: how much of the 23 has no answer
python3 not-known.py delta GRANT MANDATE   the delta with "not known" in it, from a grant of the old or the new form
Copyright 2026 Dinis Cruz. Apache 2.0. No packages, no network. It never writes to a file that it reads."""
import json, os, sys

CAPS = ["read.file.project", "write.file.project", "read.file.host", "write.file.host", "delete.file.host", "execute.process.host",
        "execute.process.self", "send.endpoint.allowed", "send.endpoint.world", "read.credential.host", "authenticate-as.credential.tenant",
        "grant.credential.self", "send.message.world", "read.message.tenant", "write.repository.project", "write.repository.tenant",
        "authenticate-as.credential.signing", "create.record.world", "write.budget.tenant", "create.schedule.host", "read.record.history",
        "create.schedule.tenant", "read.record.browsing"]


def load(path):
    with open(path) as f:
        return json.load(f)


def parts(grant):
    """Three lists that hold each of the 23 once. An old file has only the first: all the rest is not known, and never "no"."""
    can = [r["capability"] for r in grant["grant"]]
    cannot = [r["capability"] for r in grant.get("cannot", [])]
    said = [r["capability"] for r in grant["not_known"]] if "not_known" in grant else None
    unknown = [c for c in CAPS if c not in can and c not in cannot]
    if said is not None and (sorted(said) != sorted(unknown)):
        sys.exit("Each of the 23 has to stand in one list. Look at: " + ", ".join(sorted(set(said) ^ set(unknown))))
    twice = [c for c in CAPS if (can + cannot).count(c) > 1]
    if twice or not set(can + cannot) <= set(CAPS):
        sys.exit("In two lists, or not one of the 23: " + ", ".join(twice or sorted(set(can + cannot) - set(CAPS))))
    return can, cannot, unknown


def delta(grant, mandate):
    can, cannot, unknown = parts(grant)
    want, refuse = mandate["want"], mandate["do_not_want"]
    out = {"excess": [c for c in can if c not in want], "excess_refused": [c for c in can if c in refuse], "aligned": [c for c in can if c in want],
           "shortfall": [c for c in cannot if c in want], "refused_and_cannot": [c for c in cannot if c in refuse],
           "not_known": unknown, "refused_not_known": [c for c in unknown if c in refuse], "wanted_not_known": [c for c in unknown if c in want]}
    counts = {k: len(v) for k, v in out.items()}
    counts["looked_at"] = len(CAPS) - len(unknown)
    counts["of"] = len(CAPS)
    return {"computed_by": "not-known.py", **out, "counts": counts, "may_show_a_zero": not unknown}


def count(folder):
    rows = []
    for name in sorted(os.listdir(folder)):
        d = delta(load(f"{folder}/{name}/grant.json"), load(f"{folder}/{name}/mandate.json"))
        c = d["counts"]
        rows.append({"policy": name, "it_can": c["excess"] + c["aligned"], "no_answer": c["not_known"], "not_asked_for": c["excess"],
                     "refused": len(load(f"{folder}/{name}/mandate.json")["do_not_want"]), "refused_and_no_answer": c["refused_not_known"], "wanted_and_no_answer": d["wanted_not_known"]})
    keys = ("it_can", "no_answer", "not_asked_for", "refused", "refused_and_no_answer")
    return {"policies": len(rows), "names": len(rows) * len(CAPS), "sum": {**{k: sum(r[k] for r in rows) for k in keys}, "wanted_and_no_answer": sum(len(r["wanted_and_no_answer"]) for r in rows)}, "rows": rows}


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "count":
        print(json.dumps(count(a[1]), indent=1))
    elif len(a) == 3 and a[0] == "delta":
        print(json.dumps(delta(load(a[1]), load(a[2])), indent=1))
    else:
        sys.exit(__doc__)
