"""python3 copies.py PICTURE.png OUTPUT_FOLDER: makes copies as programs make them, and says if the files inside are still there. These are our programs, and no app. Apache 2.0. Needs Pillow."""
import hashlib, io, json, pathlib, sys, zipfile
from PIL import Image
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); im = Image.open(src).convert("RGB"); rows = []
def inside(b):
    try: return len(zipfile.ZipFile(io.BytesIO(b)).namelist())
    except zipfile.BadZipFile: return 0
def add(road, b, name=None):
    if name: (out / name).write_bytes(b)
    rows.append({"road": road, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "files_inside": inside(b)})
add("the file as it is", src.read_bytes())
b = io.BytesIO(); im.save(b, "PNG"); add("opened and saved again as a PNG", b.getvalue())
for w, q in ((1080, 85), (800, 70), (552, 70), (552, 40)):
    b = io.BytesIO(); im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(b, "JPEG", quality=q); add(f"a JPEG copy, {w} wide, quality {q}", b.getvalue(), f"copy-{w}-{q}.jpg")
print(json.dumps({"picture": src.name, "with": f"Pillow {Image.__version__ if hasattr(Image, '__version__') else __import__('PIL').__version__}", "copies": rows}, indent=1))
