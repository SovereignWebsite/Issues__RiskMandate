"""python3 chart.py OUTPUT_FOLDER [small]: a reading chart. JPEG copies (nine, or six smaller ones) of a white-on-dark and dark-on-light card, 1080 wide when made,
with six sizes of letters. Each copy has other words, by chance, so that no reader can guess. The answers go in answers.json.
Copyright 2026 Dinis Cruz. Apache 2.0. Needs Pillow and the font DejaVu Sans."""
import json, pathlib, random, sys
from PIL import Image, ImageDraw, ImageFont
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True); SMALL = sys.argv[2:] == ["small"]; R = random.Random(106 if SMALL else 105)
WORDS = "amber anchor basket beacon bridge button candle carpet cellar copper cotton dragon engine fabric falcon garden ginger hammer harbour island jacket kettle ladder lantern marble meadow mirror needle orange paddle parrot pencil pepper planet pocket ribbon saddle shadow silver spider statue tunnel turnip velvet violin walnut window winter".split()
SIZES = [48, 40, 34, 28, 24, 20]
COPIES = [(1080, 70), (800, 70), (800, 40), (552, 70), (552, 40), (400, 70), (400, 40), (320, 70), (320, 40)]
if SMALL: COPIES = [(280, 70), (240, 70), (240, 40), (200, 70), (160, 70), (120, 70)]
order = list(range(len(COPIES))); R.shuffle(order); answers = {}
for place, i in enumerate(order):
    w, q = COPIES[i]; im = Image.new("RGB", (1080, 1350), "#fbf6ea"); d = ImageDraw.Draw(im); d.rectangle((0, 675, 1080, 1350), fill="#1c1a17"); lines = []
    for half in (0, 1):
        y = 40 + 675 * half
        for s in SIZES:
            words = R.sample(WORDS, 5) + [str(R.randint(100, 999))]; d.text((40, y), " ".join(words), font=ImageFont.truetype("DejaVuSans.ttf", s), fill="#fff" if half else "#1c1a17"); y += int(s * 2.4)
            lines.append({"size": s, "on": "dark" if half else "light", "words": words})
    name = f"card-{place + 1}.jpg"; im.resize((w, round(w * 1.25)), Image.LANCZOS).save(OUT / name, quality=q)
    answers[name] = {"wide": w, "quality": q, "lines": lines}
(OUT / "answers.json").write_text(json.dumps(answers, indent=1))
