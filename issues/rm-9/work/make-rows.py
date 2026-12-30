"""Makes rows.json from the published grant.json files. Usage: python3 make-rows.py FOLDER_OF_VAULTS OUT.json
Reads only. The two answers for each reading row are by the rules in proposal.md; the exceptions stand here, each with its reason."""
import glob, hashlib, json, os, sys

NO_AGENT = {
    "github-actions": "a job, no assistant reads it. The machine is GitHub's, and so is the place the code came from",
    "scheduled-job": "a program, no assistant reads it",
    "browser-extension": "the extension reads it in your browser. It leaves only if the extension sends it",
}
NOT_NAMED = {"odoo-bills-integration-user", "dropbox-mcp", "gmail-readonly", "google-drive-readonly", "google-workspace-mcp", "n8n-owner-api-key"}
EXCEPTIONS = {
    ("claude-code-web", "read.record.history"): ("nobody-new", "its own earlier output, by the note. Whoever runs the assistant had it already"),
    ("n8n-owner-api-key", "read.credential.host"): ("who-runs-it", "names and types only, by the note. The secrets themselves are not shown"),
}
SENDS = {"send.endpoint.world", "send.message.world", "create.record.world"}

src, out = sys.argv[1], sys.argv[2]
rows, files = [], []
for path in sorted(glob.glob(os.path.join(src, "*", "data", "grant.json"))):
    name = path.split(os.sep)[-3]
    raw = open(path, "rb").read()
    grant = json.loads(raw)["grant"]
    files.append({"policy": name, "sha256": hashlib.sha256(raw).hexdigest(), "rows": len(grant)})
    sends = sorted(SENDS & {r["capability"] for r in grant})
    for r in grant:
        if not r["capability"].startswith("read."):
            continue
        key = (name, r["capability"])
        if key in EXCEPTIONS:
            shown, why = EXCEPTIONS[key]
        elif name in NO_AGENT:
            shown, why = "nobody-new", NO_AGENT[name]
        else:
            shown = "who-runs-it"
            why = "the assistant is not named, so neither is the company" if name in NOT_NAMED else "an assistant reads it where its model runs"
        rows.append({"policy": name, "capability": r["capability"], "undo_now": r["undo"],
                     "changes": "nothing", "shown_to": shown, "why": why,
                     "can_pass_on": sends, "undo_for_old_pages": "no" if shown == "who-runs-it" or sends else "yes",
                     "cannot_be_taken_back": shown == "who-runs-it" or bool(sends),
                     "note_now": r.get("note")})
json.dump({"schema": "rm.shown/1", "by": "cl-2.rm.conductor@dinis", "status": "proposal", "evidence": "derived",
           "files": files, "rows": rows}, open(out, "w"), indent=1, ensure_ascii=False)
n = lambda f: sum(1 for r in rows if f(r))
print("policies", len(files), "reading rows", len(rows))
print("undo now: yes", n(lambda r: r["undo_now"] == "yes"), "no", n(lambda r: r["undo_now"] == "no"), "other", n(lambda r: r["undo_now"] not in ("yes", "no")))
for v in ("who-runs-it", "nobody-new"):
    print(v, n(lambda r: r["shown_to"] == v))
print("cannot be taken back, now", n(lambda r: r["undo_now"] == "no"), "then", n(lambda r: r["cannot_be_taken_back"]))
print("changes", [(r["policy"], r["capability"], r["undo_now"], r["cannot_be_taken_back"]) for r in rows if (r["undo_now"] == "no") != r["cannot_be_taken_back"]])
print("without a way to pass on", sorted({r["policy"] for r in rows if not r["can_pass_on"]}))
