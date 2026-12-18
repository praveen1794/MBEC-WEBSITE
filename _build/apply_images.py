"""
Apply MBEC photograph paths to the generated pages (image references only).
Called automatically at the end of build.py, or run on its own:
    python3 _build/apply_images.py
Mapping lives in _build/image_map.json. Returns a log of every reference changed.
"""
import json, re, pathlib

GALLERY_ITEM = re.compile(r'<a href="(assets/images/gallery/[^"]+)" class="g-item glightbox([^"]*)"([^>]*)><img src="\1"')

def run(root=None):
    root = pathlib.Path(root or pathlib.Path(__file__).resolve().parent.parent)
    m = json.loads((root / "_build" / "image_map.json").read_text(encoding="utf-8"))
    log = []
    for html in sorted(root.glob("*.html")):
        page = html.name
        s = s0 = html.read_text(encoding="utf-8")
        # 1. gallery items (lightbox link -> full photo, <img> -> thumbnail)
        queue = list(m["galleries"].get(page, []))
        def gal(mt):
            if not queue: return mt.group(0)
            pick = queue.pop(0)
            if pick is None: return mt.group(0)
            full, thumb = pick
            log.append((page, "gallery href", mt.group(1), full)); log.append((page, "gallery img src", mt.group(1), thumb))
            return f'<a href="{full}" class="g-item glightbox{mt.group(2)}"{mt.group(3)}><img src="{thumb}"'
        s = GALLERY_ITEM.sub(gal, s)
        # 2. page-specific slots (first N occurrences, or all)
        for old, new, n in m["pages"].get(page, []):
            k = s.count(old) if n is None else min(n, s.count(old))
            for _ in range(k):
                s = s.replace(old, new, 1); log.append((page, "src/background", old, new))
        # 3. management portraits replace the initials placeholders
        for old, src, alt in m.get("portraits", {}).get(page, []):
            if old in s:
                rnd = "border-radius:50%;" if "mc-avatar" in old else ""
                new = old.split(">")[0] + f'><img src="{src}" alt="{alt}" loading="lazy" style="width:100%;height:100%;object-fit:cover;object-position:center 30%;{rnd}"></div>'
                s = s.replace(old, new, 1); log.append((page, "portrait img (replaces initials)", old, src))
        # 4. remaining page-banner backgrounds on every page
        for old, new in m["page_banners"]:
            for _ in range(s.count(old)):
                s = s.replace(old, new, 1); log.append((page, "page banner background", old, new))
        if s != s0: html.write_text(s, encoding="utf-8")
    for css, rules in m["css"].items():
        p = root / css; s = s0 = p.read_text(encoding="utf-8")
        for old, new, n in rules:
            for _ in range(s.count(old) if n is None else min(n, s.count(old))):
                s = s.replace(old, new, 1); log.append((css, "CSS background-image", old, new))
        if s != s0: p.write_text(s, encoding="utf-8")
    return log

if __name__ == "__main__":
    for row in run(): print(" | ".join(row))
