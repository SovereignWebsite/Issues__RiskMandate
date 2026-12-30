"""The answers for the 27 rows, as data. `python3 rows.py tool-sets.json` checks the ids and prints the table and the counts."""
import collections, json, sys

# id: (is it true, note), (does the way to stop it work, note), (does the identifier fit, note)
R = {
"chat.read": (("yes", ""), ("yes", "Not pasting is the only full stop"), ("yes", "RiskMandate's ChatGPT policy uses it so. Its undo says \"yes\"; the row's \"can not be unread\" is better")),
"memory.read": (("yes", ""), ("partly", "Turning memory off is right. **A temporary chat in ChatGPT \"can use existing memories\"** [O1]: choose Unpersonalized there. In Claude it is called incognito, and it does not use memory [C1]"), ("yes", "")),
"memory.write": (("yes", ""), ("yes", "In ChatGPT, deleting a chat does not always delete what was remembered from it [O2]"), ("yes", "null is right")),
"web.reach": (("yes", ""), ("partly", "**In the new Claude \"there's no web search toggle\"** [C2]. Say \"where your product has the switch\""), ("yes", "")),
"code.self": (("partly", "\"Closed\" is too strong. In Claude the box can reach package sites by default, or more [C3]"), ("partly", "Right, but with the network off \"Connectors and artifacts can still send data\" [C3]"), ("partly", "With an open network it is `send.endpoint.allowed` or `.world` as well")),
"mail.read": (("yes", ""), ("yes", "It stops new reading. What was read stays with the chat [C4, O2]"), ("yes", "")),
"mail.draft": (("yes", ""), ("yes", ""), ("yes", "null is right")),
"mail.send": (("yes", ""), ("partly", "Right about Always ask. **But Gmail in Claude has three tools that send: send, reply, forward** [C5]. Say \"every tool that sends\", and that \"Not every account has Always ask\" [C6]"), ("yes", "")),
"mail.delete": (("yes", ""), ("yes", ""), ("yes", "null is right. **Undo is too kind:** after 30 days in Trash \"The message is permanently deleted\" [G1]")),
"calendar.read": (("yes", ""), ("yes", ""), ("yes", "null is right")),
"calendar.write": (("yes", "Google Calendar \"can email its guests\" [C7]"), ("yes", "The same limit of Always ask as for mail"), ("partly", "null for the meeting. The invitation is `send.message.world`, and it can not be unsent, so \"with some work\" is too kind")),
"files.read": (("yes", ""), ("yes", ""), ("yes", "RiskMandate's Dropbox and Drive policies use it so")),
"files.write": (("partly", "It depends on the product. In Claude's Google Drive connector, \"Claude can change only files it created\" for sharing, moving and trashing [C4]"), ("partly", "Read access only is not offered everywhere. Where it is not, block the tools that change [C8]"), ("yes", "")),
"files.delete": (("partly", "The same limit in Claude's Google Drive connector [C4]"), ("partly", "The same"), ("yes", "\"For some days\" is right: 30 at Google Drive [G2]. The vocabulary says that it can not be undone")),
"files.share": (("partly", "The same limit in Claude's Google Drive connector [C4]"), ("yes", ""), ("no", "**It has one.** RiskMandate's own Dropbox policy puts a shared link under `create.record.world`")),
"browser.see": (("yes", ""), ("yes", "By reasoning. No maker's page was read for it"), ("yes", "")),
"browser.act": (("yes", "It \"can access any site you're already signed into\" [K1]"), ("yes", "Claude in Chrome also asks before a purchase, by its own page [C9]. That is one product"), ("yes", "")),
"computer.read": (("yes", ""), ("yes", "A sandbox alone is not enough: commands \"can read most of your files, including many credentials\" [K2]"), ("yes", "")),
"computer.change": (("yes", ""), ("partly", "**\"Let it work in one folder\" is not a limit by itself.** In Claude Code, by default, commands \"can change any file you can edit\" [K2]. A container, or an account of its own, is one"), ("partly", "Two things in one row: `write.file.host` is missing")),
"computer.run": (("yes", ""), ("partly", "The mode decides. In Auto it does not ask for each command [K3]"), ("yes", "")),
"computer.keys": (("yes", ""), ("yes", ""), ("yes", "")),
"computer.self": (("yes", ""), ("yes", ""), ("yes", "")),
"publish.code": (("yes", ""), ("yes", "A GitHub key can be \"limited to only access specific repositories\" [H1]. Add: a rule at GitHub for the main branch"), ("yes", "")),
"publish.world": (("yes", ""), ("yes", ""), ("yes", "")),
"money.spend": (("yes", ""), ("partly", "**A limit may only warn.** OpenAI: \"A spend limit can monitor spending without stopping requests.\" [O3] Say: a limit that stops, not one that sends a mail"), ("yes", "")),
"later.schedule": (("partly", "Not only \"at a time\". In ChatGPT a new mail or a message can start it [O4]"), ("yes", ""), ("yes", "")),
"later.agents": (("yes", ""), ("yes", ""), ("partly", "null is not right for all of it. `create.schedule.tenant` says \"a routine, a scheduled trigger, a new session\". A helper inside the same session has none")),
}
Q = ("Is it true?", "Does the way to stop it work?", "Does the identifier fit?")

rows = [r for s in json.load(open(sys.argv[1]))["sets"] for r in s["rows"]]
assert [r["id"] for r in rows] == list(R) and len(R) == 27
print("| Row | Identifier | " + " | ".join(Q) + " |\n|---|---|---|---|---|")
for r in rows:
    print("| `%s` %s | %s | " % (r["id"], r["can"], "`%s`" % r["abp"] if r["abp"] else "null")
          + " | ".join(("**%s.** %s" % (a.capitalize(), n)).strip() for a, n in R[r["id"]]) + " |")
print()
for i, q in enumerate(Q):
    c = collections.Counter(v[i][0] for v in R.values())
    print("- %s yes %d, partly %d, no %d" % (q, c["yes"], c["partly"], c["no"]))
print("- All three yes: %d of 27" % sum(all(x[0] == "yes" for x in v) for v in R.values()))
used = {r["abp"] for r in rows if r["abp"]}
print("- Identifiers used: %d; rows with null: %d" % (len(used), sum(not r["abp"] for r in rows)), file=sys.stderr)
print(sorted(used), file=sys.stderr)
