"""Build responsive WebP variants for the photographs.

A phone was downloading the same 1500px file a desktop gets. Each photo now
has several widths in WebP; build.py writes them into a srcset and the
browser takes the one it needs. EXIF is carried across because the owner's
name and copyright are embedded there for image search.

Skipped: og-*.jpg (social scrapers are unreliable with WebP) and icons.
"""
from PIL import Image
import os, re, sys

SRC = "src/assets/img"
WIDTHS = (480, 800, 1200, 1600)
SKIP = {"og-cover.jpg", "og-about.jpg", "apple-touch-icon.png"}

def variants(path):
    name = os.path.basename(path)
    if name in SKIP:
        return []
    stem = os.path.splitext(name)[0]
    im = Image.open(path)
    # a logo a few hundred pixels wide gains nothing from variants
    if im.width <= 600:
        return []
    im = im.convert("RGB") if im.mode not in ("RGB", "L") else im
    exif = im.info.get("exif")
    made = []
    targets = sorted({min(w, im.width) for w in WIDTHS} | {im.width})
    for w in targets:
        h = round(im.height * w / im.width)
        out = os.path.join(os.path.dirname(path), f"{stem}-{w}.webp")
        if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(path):
            made.append((w, out, os.path.getsize(out)))
            continue
        r = im if w == im.width else im.resize((w, h), Image.LANCZOS)
        kw = {"exif": exif} if exif else {}
        r.save(out, "WEBP", quality=85, method=6, **kw)
        made.append((w, out, os.path.getsize(out)))
    return made

def main():
    before = after = 0
    for root, _, files in os.walk(SRC):
        for f in sorted(files):
            if not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) or f in SKIP:
                continue
            # a file this script already produced, e.g. photo-floor-800.webp
            if re.search(r"-\d{3,4}\.webp$", f):
                continue
            p = os.path.join(root, f)
            made = variants(p)
            if not made:
                continue
            before += os.path.getsize(p)
            after += made[-1][2]
            print(f"{f:40s} -> {len(made)} widths "
                  f"({', '.join(str(w) for w, _, _ in made)})")
    print(f"\nlargest variant vs original: {before/1024:.0f} KB -> {after/1024:.0f} KB")

if __name__ == "__main__":
    main()
