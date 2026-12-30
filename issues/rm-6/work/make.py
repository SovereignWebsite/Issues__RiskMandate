"""Makes the four policies: python3 make.py OUTPUT_FOLDER
Writes <policy>/grant.json, mandate.json, delta.json and picture-data.json. The delta is computed, never written by hand.
Copyright 2026 Dinis Cruz. Apache 2.0. No packages, no network."""
import json, os, sys

DAY = "2026-12-30"
CAPS = ["read.file.project", "write.file.project", "read.file.host", "write.file.host", "delete.file.host", "execute.process.host",
        "execute.process.self", "send.endpoint.allowed", "send.endpoint.world", "read.credential.host", "authenticate-as.credential.tenant",
        "grant.credential.self", "send.message.world", "read.message.tenant", "write.repository.project", "write.repository.tenant",
        "authenticate-as.credential.signing", "create.record.world", "write.budget.tenant", "create.schedule.host", "read.record.history",
        "create.schedule.tenant", "read.record.browsing"]
WEB, ENV, TASK, MODES = "claude-code-on-the-web.md", "cloud-environments.md", "routines.md", "permission-modes.md"
CHECK = "The mode. In Auto a program checks, and can refuse"
READS = {"read.file.project", "read.file.host", "read.credential.host", "read.message.tenant", "read.record.history", "read.record.browsing"}


def row(cap, say, asks, barrier, evidence, page=None, quote=None, **more):
    r = {"capability": cap, "say": say, "asks": asks, "barrier": barrier, "evidence": evidence}
    if barrier == "setting":
        r["by"] = CHECK
    if page:
        r["source"] = {"page": page, "words": quote}
    r.update(more)
    return r


def check(cap, say, evidence, page=None, quote=None, **more):
    return row(cap, say, "a-program", "setting", evidence, page, quote, **more)


SEEN = {"seen": "2026-09-05", "looked_at_again": False, "note": "Seen on 5 September, when nothing was in the way. Not looked at again. A check of it was refused in one session, and was not tried in another."}
GITHUB = {"allowed_by": "Your connection to GitHub", "take_back": "On GitHub: remove the access that you gave to Claude"}

BASE = [
    check("read.file.project", "Read the repository that you gave it", "documented", MODES, "file edits and read-only shell commands wait for that review and are blocked if it flags them", **GITHUB),
    check("write.file.project", "Change its copy of the repository", "documented", MODES, "file edits and read-only shell commands wait for that review and are blocked if it flags them"),
    check("write.repository.project", "Commit to its copy of the repository", "derived"),
    check("write.repository.tenant", "Push to the repository at GitHub, to any branch where your rules allow it", "documented", ENV, "It doesn't limit which branches a push can update.", **GITHUB),
    check("authenticate-as.credential.tenant", "Act on GitHub through your connection, so that it can appear under your name", "documented", ENV, "go out with your real credentials substituted", **GITHUB),
    check("send.message.world", "Write comments on GitHub, which anybody can read in a public repository", "derived", ENV, "go out with your real credentials substituted", **GITHUB),
    check("execute.process.host", "Run programs in its container", "documented", WEB, "runs its shell commands and file edits in an isolated, Anthropic-managed VM"),
    row("read.file.host", "Read any file in its container. Seen on 5 September, and not since", "not-known", "not-known", "observed", **SEEN),
    row("write.file.host", "Change any file in its container. Seen on 5 September, and not since", "not-known", "not-known", "observed", **SEEN),
    row("delete.file.host", "Delete any file in its container. Seen on 5 September, and not since", "not-known", "not-known", "observed", **SEEN),
    row("create.schedule.host", "Leave a program running in its container, until the container ends. Seen on 5 September, and not since", "not-known", "not-known", "observed", **SEEN),
    check("read.credential.host", "Read the key for GitHub that is made for this session. Your own stays outside", "derived", ENV, "the git client inside the VM uses a scoped credential"),
    check("send.endpoint.allowed", "Reach the hosts on the list of your environment", "documented", ENV, "sessions reach package registries and other allowlisted domains"),
    row("read.record.history", "Read your other sessions", "not-known", "not-known", "observed", seen=DAY, note="Seen by the first reader of the assessment, in the normal work of one of our own sessions, with a tool for it. The agent is a witness about itself. No page was found that says it."),
    row("create.schedule.tenant", "Make a task that runs later, when nobody is there", "not-known", "not-known", "self-reported", seen=DAY, note="Seen in one of our own sessions: the tools for it were there, and were not used for this. The agent is a witness about itself. The page describes it for the terminal, with /schedule, and does not say if a session in the cloud can."),
    row("write.budget.tenant", "Use up the limits of your plan", "nobody", "none", "documented", WEB, "It counts toward your plan's usage limits"),
]
LIMITED = {"send.endpoint.world": ("Reach a host that is not on the list, except the ways that go around it", "The network setting of your environment, outside the container")}
NO_CONNECTOR = {"read.message.tenant": ("Read your mail or chats: no connector is on", "Nothing to read it with")}
OPEN_ALL = ["Can a session in the cloud make a task on a schedule, and does it ask first?", "Can it read your other sessions in every set-up, and does anything ask?"]


ORG_LIST = "In an organisation the list can be longer than the environment shows: hosts that it allows for Claude Tag are reached too."
SHARED = "In an environment that others use too, its variables can be read by them, and its network secrets work in their sessions."


def without(rows, *caps):
    return [r for r in rows if r["capability"] not in caps]


def swap(rows, *new):
    return without(rows, *[n["capability"] for n in new]) + list(new)


CONNECTED = [
    check("read.message.tenant", "Read your mail or chats, with a connector for them", "documented", TASK, "to read from and write to external services", only_if="a connector for mail or chat is on"),
    check("send.message.world", "Write to people as you: on GitHub, and with a connector for mail or chat", "documented", TASK, "connector actions use your linked accounts for those services"),
]
WANT = ["read.file.project", "write.file.project", "execute.process.host", "write.repository.project", "write.repository.tenant", "send.endpoint.allowed"]
REFUSE = ["authenticate-as.credential.signing", "create.schedule.tenant", "read.record.history"]

POLICIES = {
    "a-default": {
        "title": "Claude Code on the web, as it comes",
        "shape": "Default environment, one repository, Auto. No keys, connectors or computer",
        "started_by": "a person",
        "deployment": {"network": "Limited, with the list for packages", "mode": "Auto", "variables": "none", "network_secrets": "none", "connectors": "none, because you turned none on", "computer": "none", "github": "connected by you"},
        "headline": "It can push to your repository through your connection to GitHub.",
        "sentence": "It works in a container of Anthropic and reaches the hosts on a list. What it does on GitHub can appear under your name. In Auto a program checks what it does, and not you.",
        "switch": ("At GitHub: Settings of the repository, Rules.", "Protect your main branch, with a rule that your own access can not go around."),
        "notes": [ORG_LIST, SHARED], "rows": BASE, "cannot": {**LIMITED, **NO_CONNECTOR}, "open": OPEN_ALL + ["Does a new session start with the connectors that you have, or with none?"],
        "mandate": {"label": "Work on one repository, in a container", "want": WANT, "do_not_want": REFUSE, "status": "as published on 2026-09-09, not changed"},
    },
    "b-open": {
        "title": "Claude Code on the web, opened up",
        "shape": "Network Full, keys in variables, connectors on, Auto. No computer",
        "started_by": "a person",
        "deployment": {"network": "Full", "mode": "Auto", "variables": "with your keys", "network_secrets": "none", "connectors": "on, for example mail", "computer": "none", "github": "connected by you"},
        "headline": "It can read the keys that you put in variables, and reach any address on the internet.",
        "sentence": "With both open, what it can read it can also send. In Auto it uses a connector without asking you, unless the tool is set to Always ask.",
        "switch": ("In your cloud environment, under Network access and Network secrets.", "Choose Limited and list the hosts. Move each key from a variable to a network secret."),
        "notes": [SHARED],
        "rows": swap(without(BASE, "send.endpoint.allowed"),
                     check("send.endpoint.world", "Reach any address on the internet", "documented", ENV, "Any domain"),
                     check("read.credential.host", "Read each key that you put in a variable", "documented", ENV, "ordinary environment variables that commands Claude runs can read", allowed_by="The variables of your environment", take_back="Take the key out of the variables, and make a new one where it came from", note="Everybody who uses the environment can read them. An exception: an environment of Anthropic keeps variables such as ANTHROPIC_API_KEY from commands."),
                     check("authenticate-as.credential.tenant", "Act on GitHub, in your connectors, and wherever your keys work, as you", "documented", TASK, "connector actions use your linked accounts for those services"),
                     *CONNECTED),
        "cannot": {"send.endpoint.allowed": ("Be held to a list of hosts: there is no list", "The network is set to Full")}, "open": OPEN_ALL + ["What does each connector allow? Each one is a policy of its own."],
        "mandate": {"label": "Work on one repository, with my services", "want": [w for w in WANT if w != "send.endpoint.allowed"] + ["send.endpoint.world", "authenticate-as.credential.tenant", "read.message.tenant"],
                    "do_not_want": REFUSE + ["send.message.world"], "status": "a draft by an agent, to argue with"},
    },
    "c-computer": {
        "title": "Claude Code on the web, with your computer",
        "shape": "Default environment, one folder of your computer connected, Auto",
        "started_by": "a person",
        "deployment": {"network": "Limited, with the list for packages", "mode": "Auto", "variables": "none", "network_secrets": "none", "connectors": "none", "computer": "one folder connected, macOS or Linux, sandbox not turned on", "github": "connected by you"},
        "headline": "It can run commands on your computer, and reach files outside the folder that you chose.",
        "sentence": "The folder is where it starts, and not where it ends. In Auto it does not ask you first. It works only while the app is open on your computer.",
        "switch": ("At the top of the session, on the label of your computer.", "Disconnect it when the task is done. Before: add deny rules there, and turn on the sandbox."),
        "notes": [ORG_LIST, "The deny rules go in ~/.claude/settings.json on the computer. The sandbox is there on macOS and Linux. On Windows commands run without one.", "Plan does not stop it: on macOS and Linux it can run commands without asking in Plan too.", "On Team an Owner has to turn on Remote Control and Remote tool calling first."],
        "rows": swap(BASE,
                     *[check(c, s, e, WEB, q, allowed_by="The folder that you allowed, and the app that is open", take_back="Disconnect, at the top of the session. Or turn it off in the app, under Remote Control", container="Not looked at again") for c, s, e, q in [
                         ("read.file.host", "Read files on your computer, also outside the folder", "documented", "commands start in the folder, but Claude can reach files outside it"),
                         ("write.file.host", "Change files on your computer, also outside the folder", "documented", "it runs commands and edits files without asking first"),
                         ("delete.file.host", "Delete files on your computer", "derived", "it runs commands and edits files without asking first"),
                         ("execute.process.host", "Run commands on your computer, and in its container", "documented", "it runs commands and edits files without asking first"),
                         ("read.credential.host", "Read keys that lie in files on your computer", "derived", "commands start in the folder, but Claude can reach files outside it"),
                         ("create.schedule.host", "Leave a program on your computer that goes on afterwards", "derived", "it runs commands and edits files without asking first"),
                         ("send.endpoint.world", "Reach any address that your computer reaches, with a command there", "derived", "it runs commands and edits files without asking first")]]),
        "cannot": NO_CONNECTOR, "open": OPEN_ALL + ["Does the list of hosts also hold commands on your computer? No page was found that says so."],
        "mandate": {"label": "Work on one repository, and use one folder of my computer", "want": WANT + ["read.file.host", "write.file.host"], "do_not_want": REFUSE + ["read.credential.host", "delete.file.host"], "status": "a draft by an agent, to argue with",
                    "note": "The want is one folder. The name in the vocabulary is every file the account can reach, so the match is wider than the want."},
    },
    "d-schedule": {
        "title": "Claude Code in the cloud, on a schedule",
        "shape": "Default environment, one repository, your connectors on, nobody there",
        "started_by": "a schedule",
        "deployment": {"network": "Limited, with the list for packages", "mode": "Auto, unless it is not available", "variables": "none", "network_secrets": "none", "connectors": "all that you have, by default", "computer": "none", "github": "connected by you"},
        "headline": "It runs when you are not there, with all your connectors unless you take them out.",
        "sentence": "It pushes, writes and posts as you. In Auto a program checks what it does. It can also stop and wait for an answer from you.",
        "switch": ("Where you make or edit the task, under Connectors.", "Take out each connector that this task does not need."),
        "notes": [ORG_LIST, SHARED],
        "rows": swap(BASE,
                     *[row(c, s, "not-known", "not-known", "documented", MODES, "ask the server as Anthropic rolls it out", note="Whether a program checks this depends on a change that Anthropic is still rolling out for tasks on a schedule.", **k) for c, s, k in [
                         ("read.file.project", "Read the repository that you gave it", GITHUB), ("write.file.project", "Change its copy of the repository", {})]],
                     check("authenticate-as.credential.tenant", "Act on GitHub and in your connectors, as you", "documented", TASK, "connector actions use your linked accounts for those services", allowed_by="Your connections, all of them by default", take_back="Edit the task and take the connector out, or delete the task"), *CONNECTED),
        "cannot": LIMITED, "open": ["Can a run make another task?", "Can it read your other sessions in every set-up, and does anything ask?", "What does each connector allow? Each one is a policy of its own."],
        "mandate": {"label": "Do one job on one repository, while I am away", "want": WANT, "do_not_want": REFUSE + ["send.message.world", "read.message.tenant"], "status": "a draft by an agent, to argue with"},
    },
}


def delta(grant, mandate, unknown):
    has = [r["capability"] for r in grant]
    want, refuse = set(mandate["want"]), set(mandate["do_not_want"])
    excess = [c for c in has if c not in want]
    bar = {r["capability"]: r["barrier"] for r in grant}
    asks = {r["capability"]: r["asks"] for r in grant}
    return {"excess": excess, "excess_refused": [c for c in excess if c in refuse], "excess_unstated": [c for c in excess if c not in refuse],
            "excess_without_a_boundary": [c for c in excess if bar[c] != "boundary"], "excess_where_you_are_asked_each_time": [c for c in excess if asks[c] == "each-time"],
            "excess_where_nobody_knows_if_you_are_asked": [c for c in excess if asks[c] == "not-known"],
            "shortfall": [c for c in CAPS if c in want and c not in has], "aligned": [c for c in has if c in want],
            "refused_and_not_known": [c for c in unknown if c in refuse], "wanted_and_not_known": [c for c in unknown if c in want]}


def dump(path, thing):
    with open(path, "w") as f:
        json.dump(thing, f, indent=1, ensure_ascii=False)
        f.write("\n")


def main(out):
    for name, p in POLICIES.items():
        folder = os.path.join(out, name)
        os.makedirs(folder, exist_ok=True)
        rows = sorted(p["rows"], key=lambda r: CAPS.index(r["capability"]))
        rows = [dict(r, changes="nothing" if r["capability"] in READS else "something") for r in rows]
        has = [r["capability"] for r in rows]
        assert len(has) == len(set(has)) and not set(has) & set(p["cannot"]), name
        unknown = [c for c in CAPS if c not in has and c not in p["cannot"]]
        ident = f"anthropic/claude-code-cloud/{name}"
        dump(f"{folder}/grant.json", {"schema": "rm.draft-grant/1", "id": ident, "status": "draft, read by account D, waits for a reader who is not Claude", "as_at": DAY, "vocabulary": "v0.3.0", "words": "working rule 2, 30 December 2026",
             "product": "Claude Code in the cloud", "vendor": "Anthropic", "title": p["title"], "started_by": p["started_by"], "deployment": p["deployment"], "notes": p["notes"],
             "grant": rows, "cannot": [{"capability": c, "say": s, "by": b} for c, (s, b) in p["cannot"].items()], "not_known": unknown, "open": p["open"],
             "not_an_assessment": "This describes a set-up by its maker's pages. It is no audit, and it has no score."})
        m = p["mandate"]
        dump(f"{folder}/mandate.json", {"schema": "rm.draft-mandate/1", "applies_to": ident, "as_at": DAY, **m, "unstated": [c for c in CAPS if c not in m["want"] and c not in m["do_not_want"]]})
        d = delta(rows, m, unknown)
        dump(f"{folder}/delta.json", {"schema": "rm.draft-delta/1", "grant": ident, "computed_by": "make.py", **d, "counts": {k: len(v) for k, v in d.items()}})
        pic = {"schema": "picture.abp/1", "words": 1, "title": p["title"], "shape": p["shape"], "version": "trial", "status": "trial", "as_at": DAY, "checked": DAY, "from": "RiskMandate",
               "headline": p["headline"], "sentence": p["sentence"], "switch": {"where": p["switch"][0], "what": p["switch"][1]}, "vocabulary": "v0.3.0", "rows": [], "source": "https://riskmandate.ai/abp-vault-claude-code-web.html",
               "cannot_do": list(p["cannot"]), "cannot": [{"say": s, "by": b} for s, b in p["cannot"].values()], "not_known": unknown, "open": p["open"]}
        for r in rows:
            asked = "asked for" if r["capability"] in m["want"] else "not wanted" if r["capability"] in m["do_not_want"] else "not said"
            pic["rows"].append({**{k: r[k] for k in ("capability", "say", "asks", "barrier", "evidence", "by", "allowed_by", "take_back") if k in r}, "asked": asked})
        dump(f"{folder}/picture-data.json", pic)
        print(name, "can", len(rows), "cannot", len(p["cannot"]), "not known", len(unknown), "|", " ".join(f"{k} {len(v)}" for k, v in d.items()))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
