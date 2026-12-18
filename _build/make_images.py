"""Generates labelled SVG placeholder images. Replace each with an approved photograph of the same name."""
import pathlib, random
R = pathlib.Path(__file__).resolve().parent.parent / "assets"
def scene(seed, sky1, sky2, ground, label, w=1600, h=1000):
    random.seed(seed)
    b = []
    x = 80
    while x < w - 120:
        bw = random.randint(180, 340); bh = random.randint(220, 460)
        top = h * .72 - bh
        b.append(f'<rect x="{x}" y="{top:.0f}" width="{bw}" height="{bh}" rx="6" fill="#f4f6fb" opacity=".92"/>')
        for wy in range(int(top) + 30, int(h * .72) - 40, 56):
            for wx in range(x + 22, x + bw - 40, 52):
                b.append(f'<rect x="{wx}" y="{wy}" width="30" height="34" rx="3" fill="#9fb2d6" opacity=".75"/>')
        x += bw + random.randint(30, 90)
    trees = "".join(f'<circle cx="{random.randint(0,w)}" cy="{h*.74:.0f}" r="{random.randint(28,60)}" fill="#2f6b3d" opacity=".9"/>' for _ in range(14))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky1}"/><stop offset="1" stop-color="{sky2}"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="url(#s)"/><circle cx="{w*.82:.0f}" cy="{h*.2:.0f}" r="70" fill="#F5B01F" opacity=".85"/>
{''.join(b)}<rect y="{h*.72:.0f}" width="{w}" height="{h*.28:.0f}" fill="{ground}"/>{trees}
<text x="{w/2:.0f}" y="70" fill="#fff" opacity=".6" font-family="Arial,sans-serif" font-size="30" text-anchor="middle">{label} – replace with approved photo</text></svg>'''
def icon_tile(label, c1, c2, glyph, w=1200, h=800):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<pattern id="p" width="60" height="60" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="2" fill="#fff" opacity=".18"/></pattern></defs>
<rect width="{w}" height="{h}" fill="url(#g)"/><rect width="{w}" height="{h}" fill="url(#p)"/>
<g transform="translate({w/2:.0f} {h/2-20:.0f})" fill="none" stroke="#F5B01F" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity=".95">{glyph}</g>
<text x="{w/2:.0f}" y="70" fill="#fff" opacity=".55" font-family="Arial,sans-serif" font-size="30" text-anchor="middle">{label} – replace with approved photo</text></svg>'''
G = {
 "chip": '<rect x="-90" y="-90" width="180" height="180" rx="18"/><path d="M-130 -50h40M-130 0h40M-130 50h40M90 -50h40M90 0h40M90 50h40M-50 -130v40M0 -130v40M50 -130v40M-50 90v40M0 90v40M50 90v40"/>',
 "brain": '<circle r="110"/><path d="M-60 -40q60 -60 120 0M-70 20q70 60 140 0M0 -110v220"/>',
 "wave": '<path d="M-160 0q40 -90 80 0t80 0t80 0t80 0"/><circle r="130"/>',
 "bolt": '<path d="M20 -140l-90 150h70l-20 130 100 -170h-70z"/>',
 "gear": '<circle r="60"/><path d="M0 -130v40M0 90v40M-130 0h40M90 0h40M-92 -92l28 28M64 64l28 28M-92 92l28 -28M64 -64l28 -28"/>',
 "bridge": '<path d="M-170 60h340M-150 60v-60M150 60v-60M-170 0q170 -150 340 0M-90 -50v110M0 -75v135M90 -50v110"/>',
 "book": '<path d="M0 -90v190M0 -90q-80 -40 -160 0v190q80 -40 160 0q80 -40 160 0v-190q-80 -40 -160 0"/>',
 "flask": '<path d="M-40 -130h80M-25 -130v80l-90 150h230l-90 -150v-80"/>',
 "board": '<rect x="-150" y="-100" width="300" height="180" rx="10"/><path d="M-60 120l60 -40 60 40"/>',
 "bed": '<path d="M-160 80v-150M-160 20h320v60M-160 -20h320M-120 -20v-40h80v40"/>',
 "bus": '<rect x="-150" y="-110" width="300" height="190" rx="24"/><path d="M-150 -20h300"/><circle cx="-90" cy="100" r="22"/><circle cx="90" cy="100" r="22"/>',
 "ball": '<circle r="110"/><path d="M-110 0h220M0 -110q60 110 0 220M0 -110q-60 110 0 220"/>',
 "star": '<path d="M0 -120l35 75 80 10-58 56 15 80-72-38-72 38 15-80-58-56 80-10z"/>',
 "people": '<circle cx="-60" cy="-50" r="40"/><circle cx="60" cy="-50" r="40"/><path d="M-140 100q80 -110 160 0M-20 100q80 -110 160 0"/>',
}
N, N2 = "#203A72", "#0f1f45"
files = {
 "images/campus/campus-1.svg": scene(1, "#5d86c7", "#c9d7ef", "#3e7a4c", "Campus main block"),
 "images/campus/campus-2.svg": scene(2, "#3a5a96", "#f2c27a", "#46734f", "Campus at sunset"),
 "images/campus/campus-3.svg": scene(3, "#7aa2d9", "#e8eef8", "#4a8156", "Campus aerial view"),
 "images/campus/about-1.svg": scene(4, "#6f94cf", "#dfe7f4", "#3e7a4c", "Academic block", 1200, 900),
 "images/campus/about-2.svg": icon_tile("Students in class", N, "#3b5ba5", G["people"]),
}
for slug, g in [("cse","chip"),("aids","brain"),("ece","wave"),("eee","bolt"),("mech","gear"),("civil","bridge")]:
    files[f"images/departments/{slug}.svg"] = icon_tile(f"{slug.upper()} department", N, "#2f4f94", G[g])
for slug, g in [("library","book"),("laboratories","flask"),("classrooms","board"),("hostel","bed"),("transport","bus"),("sports","ball")]:
    files[f"images/facilities/{slug}.svg"] = icon_tile(slug.title(), N2, N, G[g])
for i, g in enumerate(["star","people","ball"], 1):
    files[f"images/events/event-{i}.svg"] = icon_tile(f"Event {i}", "#2a478a", N2, G[g])
pal = [("#203A72","#3b5ba5"),("#0f1f45","#203A72"),("#2a478a","#5174bd"),("#16295a","#2f4f94")]
for i in range(1, 9):
    if i % 3 == 1: files[f"images/gallery/gallery-{i}.svg"] = scene(10+i, "#6a8fcb", "#dde6f5", "#3e7a4c", f"Gallery {i}", 1200, 900)
    else:
        c = pal[i % 4]; files[f"images/gallery/gallery-{i}.svg"] = icon_tile(f"Gallery {i}", c[0], c[1], G[list(G)[i % len(G)]])
files["logo/mbec-logo.svg"] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><title>MBEC logo placeholder</title>
<circle cx="60" cy="60" r="56" fill="#203A72"/><circle cx="60" cy="60" r="48" fill="none" stroke="#F5B01F" stroke-width="3"/>
<path d="M60 26l26 12-26 12-26-12z" fill="#F5B01F"/><path d="M42 44v12q18 10 36 0v-12" fill="none" stroke="#F5B01F" stroke-width="3"/>
<text x="60" y="88" fill="#fff" font-family="Poppins,Arial,sans-serif" font-weight="800" font-size="22" text-anchor="middle">MBEC</text></svg>'''
for p, s in files.items():
    f = R / p; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(s)
print(len(files), "images")
