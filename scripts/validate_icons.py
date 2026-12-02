from pathlib import Path
import json
from urllib.parse import urlsplit
from PIL import Image

root = Path("public")
a = json.loads((root / "manifest.json").read_text())
b = json.loads((root / "manifest.webmanifest").read_text())
assert a == b
assert (a["id"], a["start_url"], a["scope"]) == ("/", "/", "/")
assert [s["url"] for s in a["shortcuts"]] == ["/recipes/", "/registry/"]
navy = (10, 27, 48)
sw = (root / "sw.js").read_text()
for group in [a["icons"], *(s["icons"] for s in a["shortcuts"])]:
    assert {(i["sizes"], i["purpose"]) for i in group} == {(f"{n}x{n}", p) for n in (192, 512) for p in ("any", "maskable")}
    for i in group:
        p = root / urlsplit(i["src"]).path.lstrip("/")
        assert i["src"] in sw, i["src"]
        n = int(i["sizes"].split("x")[0])
        assert p.stat().st_size < 35000, p
        with Image.open(p) as im:
            assert im.size == (n, n), p
            assert im.convert("RGBA").getchannel("A").getextrema() == (255, 255), p
            rgb = im.convert("RGB")
            assert rgb.getpixel((0, 0)) == navy, p
            if i["purpose"] == "maskable":
                for y in range(n):
                    for x in range(n):
                        if ((x+.5-n/2)**2+(y+.5-n/2)**2)**.5 > n*.4+1:
                            assert rgb.getpixel((x,y)) == navy, (p,x,y)
for n in (16,32,48,180):
    p = root / "icons" / ("apple-touch-icon.png" if n==180 else f"favicon-{n}.png")
    with Image.open(p) as im:
        assert im.size == (n,n)
        im.load()
with Image.open(root / "favicon.ico") as im:
    assert im.ico.sizes() == {(16,16),(32,32),(48,48)}
    for size in im.ico.sizes():
        assert im.ico.getimage(size).size == size
assert (root / "icons/cousinstuff-seal.svg").is_file()
page = (root / "index.html").read_text()
for s in ("favicon-16.png","favicon-32.png","favicon-48.png","apple-touch-icon.png","cousinstuff-seal.svg"):
    assert s in page, s
print("Icon assets and maskable geometry verified")
