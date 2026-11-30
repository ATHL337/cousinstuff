"""Deterministic post-Hugo social cards. Never modify source hero photos."""
import argparse
import hashlib
import html
import io
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from PIL import Image, ImageDraw, ImageFont, ImageOps

SIZE = (1200, 630)
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
NAVY = (8, 21, 38)
YELLOW = (242, 194, 48)
WHITE = (248, 250, 252)
MUTED = (203, 213, 225)
GREEN = (119, 241, 149)
META = re.compile(r"<meta\b[^>]*>", re.I)
SOCIAL_KEYS = {"og:image", "og:image:width", "og:image:height", "og:image:type",
               "og:image:alt", "twitter:image", "twitter:image:alt"}


def font(size, bold=False, mono=False):
    name = "DejaVuSansMono" if mono else "DejaVuSans"
    return ImageFont.truetype(str(FONT_DIR / (name + ("-Bold" if bold else "") + ".ttf")), size)


def fit(draw, text, width, max_lines, start, minimum, bold=False):
    for size in range(start, minimum - 1, -1):
        f = font(size, bold)
        lines = []
        line = ""
        for word in text.split():
            candidate = (line + " " + word).strip()
            if draw.textlength(candidate, font=f) <= width:
                line = candidate
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
        if len(lines) <= max_lines and all(draw.textlength(x, font=f) <= width for x in lines):
            return f, lines
    return None, []


def approval_lines(row):
    rating = row["rads"]
    if rating["model"] != "approval":
        return None
    yes, n, household = (rating[k] for k in ("approved", "evaluated", "household"))
    if not all(type(x) is int for x in (yes, n, household)) or not 0 <= yes <= n <= household or n == 0:
        raise ValueError("Invalid approval counts")
    unanimous = yes == n == household
    if (rating["notification"] == "Everyone liked that") != unanimous:
        raise ValueError("Inconsistent unanimous approval notification")
    score = rating["scoreDisplay"]
    if score != str(round(100 * yes / n)):
        raise ValueError("Inconsistent RADS score")
    return {"score": score, "notification": unanimous,
            "count": f"{yes}/{n} approved",
            "sample": f"{n}/{household} family members evaluated" if n < household else ""}


def render(row, source):
    with Image.open(source) as original:
        photo = ImageOps.fit(ImageOps.exif_transpose(original).convert("RGB"),
                             (650, SIZE[1]), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    canvas = Image.new("RGB", SIZE, NAVY)
    canvas.paste(photo, (550, 0))
    # A short, deterministic gradient blends the photo into the text area.
    fade = Image.new("L", (150, 1))
    fade.putdata([round(255 * (1 - x / 149)) for x in range(150)])
    canvas.paste(NAVY, (550, 0, 700, SIZE[1]), fade.resize((150, SIZE[1])))
    d = ImageDraw.Draw(canvas)
    x = 48
    d.text((x, 48), "COUSINSTUFF", font=font(28, True), fill=YELLOW)
    f, lines = fit(d, row["title"], 555, 3, 58, 30, True)
    if not f or not lines:
        raise ValueError("Title cannot fit social card: " + row["title"])
    y = 118
    for line in lines:
        d.text((x, y), line, font=f, fill=WHITE)
        y += f.size + 8
    subtitle = row.get("subtitle", "")
    if subtitle:
        sf, sl = fit(d, subtitle, 540, 2, 26, 20)
        if sf and y + len(sl) * (sf.size + 6) <= 340:
            for line in sl:
                d.text((x, y + 6), line, font=sf, fill=MUTED)
                y += sf.size + 6
    approval = approval_lines(row)
    if approval:
        if approval["notification"]:
            d.rounded_rectangle((x, 365, 581, 434), radius=10, fill=(16, 41, 27),
                                outline=(53, 134, 75), width=2)
            d.text(((x + 581) // 2, 399), "[ Everyone liked that ]",
                   anchor="mm", font=font(30, True, True), fill=GREEN)
        d.text((x, 469), "RADS " + approval["score"], font=font(48, True), fill=YELLOW)
        d.text((x, 535), approval["count"], font=font(27, True), fill=MUTED)
        if approval["sample"]:
            d.text((x, 575), approval["sample"], font=font(19), fill=MUTED)
    else:
        d.text((x, 548), "COUSINSTUFF.COM", font=font(24, True), fill=MUTED)
    # Keep the original untouched; produce one compressed, metadata-free JPEG.
    for quality in (88, 82, 75, 68):
        output = io.BytesIO()
        canvas.save(output, format="JPEG", quality=quality, optimize=True, progressive=True)
        if output.tell() <= 300 * 1024:
            return output.getvalue()
    if output.tell() > 500 * 1024:
        raise ValueError("Social image exceeds 500 KiB")
    return output.getvalue()


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def social_metadata(document, image_url, alt):
    parser = Tags()
    parser.feed(document)
    canonical = [a.get("href", "") for t, a in parser.tags
                 if t == "link" and a.get("rel") == "canonical"]
    if len(canonical) != 1 or urlsplit(canonical[0]).scheme not in ("http", "https"):
        raise ValueError("Missing absolute canonical URL")
    url = urljoin(canonical[0], image_url)
    values = [
        ("property", "og:image", url),
        ("property", "og:image:width", "1200"),
        ("property", "og:image:height", "630"),
        ("property", "og:image:type", "image/jpeg"),
        ("property", "og:image:alt", alt),
        ("name", "twitter:image", url),
        ("name", "twitter:image:alt", alt),
    ]
    inserted = False
    replacement = "".join(f'<meta {kind}="{key}" content="{html.escape(value, quote=True)}">'
                          for kind, key, value in values)

    def replace(match):
        nonlocal inserted
        p = Tags()
        p.feed(match.group())
        attrs = p.tags[0][1]
        key = attrs.get("property") or attrs.get("name")
        if key not in SOCIAL_KEYS:
            return match.group()
        if not inserted:
            inserted = True
            return replacement
        return ""

    result = META.sub(replace, document)
    if not inserted:
        raise ValueError("Missing existing social image metadata")
    return result


def safe_source(public, row):
    path = row.get("image", "")
    if (not re.fullmatch(r"/img/recipes/[a-zA-Z0-9_./-]+\.(?:jpg|jpeg|png|webp)", path, re.I)
            or ".." in path.split("/") or "//" in path
            or Path(path).stem.lower() == "default"):
        raise ValueError("Opted-in recipe requires a real local hero: " + row["title"])
    source = public / path.lstrip("/")
    if not source.is_file():
        raise ValueError("Missing opted-in source: " + str(source))
    return source


def generate(public):
    rows = json.loads((public / "recipes/index.json").read_text(encoding="utf-8"))
    count = 0
    for row in rows:
        if row.get("socialPhoto") is not True:
            continue
        route = row["permalink"]
        if not re.fullmatch(r"/recipes/[a-z0-9_-]+/", route):
            raise ValueError("Unsafe recipe permalink: " + route)
        source = safe_source(public, row)
        jpeg = render(row, source)
        digest = hashlib.sha256(jpeg).hexdigest()[:16]
        slug = route.strip("/").split("/")[-1]
        image_url = f"/img/og/generated/{slug}-{digest}.jpg"
        target = public / image_url.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_bytes() != jpeg:
            target.write_bytes(jpeg)
        page = public / route.lstrip("/") / "index.html"
        original = page.read_text(encoding="utf-8")
        rating = approval_lines(row)
        alt = row["title"] + " — authentic meal photo"
        if rating:
            alt += f"; RADS {rating['score']}, {rating['count']}"
            if rating["sample"]:
                alt += "; " + rating["sample"]
            if rating["notification"]:
                alt += "; Everyone liked that"
        updated = social_metadata(original, image_url, alt)
        if updated != original:
            page.write_text(updated, encoding="utf-8")
        print(f"{slug}: {image_url} ({len(jpeg)} bytes)")
        count += 1
    print(f"Social previews generated: {count}")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--public", type=Path, default=Path("public"))
    generate(parser.parse_args().public)
