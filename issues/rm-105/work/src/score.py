"""python3 score.py ANSWERS.json READING.json...: how many of the six words of each line were read right. READING: {"card-1.jpg": ["line", ... 12 lines]}. Apache 2.0."""
import json, sys
A = json.load(open(sys.argv[1]))
for f in sys.argv[2:]:
    r = json.load(open(f)); print(f"\n{f}\n| Wide | JPEG quality | " + " | ".join(f"{l['size']} px" for l in A["card-1.jpg"]["lines"][:6]) + " |\n|" + "---|" * 8)
    for n, a in sorted(A.items(), key=lambda x: (-x[1]["wide"], -x[1]["quality"])):
        assert len(r[n]) == 12, (f, n, len(r[n])); got = [sum(w == g for w, g in zip(l["words"], t.lower().split())) for l, t in zip(a["lines"], r[n])]
        print(f"| {a['wide']} | {a['quality']} | " + " | ".join(f"{got[i] + got[i + 6]} of 12" for i in range(6)) + " |")
