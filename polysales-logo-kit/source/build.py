"""Build the PolySales Price Tag logo kit: SVGs, PNGs, ICO."""
import os, json, subprocess, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb
from PIL import Image

OUT = "/home/claude/kit/polysales-logo-kit"
FONTDIR = "/home/claude/fonts/package/files"
for d in ("svg/mark", "svg/lockup", "svg/icon", "svg/og", "png", "public", "public/brand"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

INK = "#14161B"
WHITE = "#FFFFFF"
EMBER = "#F25C1F"
MUTED_L = "#555B6A"
MUTED_D = "#A6ABB8"
GROUND_L = "#F2F3F5"
WORDMARK = ("Poly", "Sales")
TAGLINE = "Tag every sale"

# ---------- fonts ----------
def load(weight):
    woff = os.path.join(FONTDIR, f"manrope-latin-{weight}-normal.woff")
    ttf = f"/home/claude/fonts/manrope-{weight}.ttf"
    if not os.path.exists(ttf):
        f = TTFont(woff); f.flavor = None; f.save(ttf)
    tt = TTFont(ttf)
    blob = hb.Blob.from_file_path(ttf)
    return tt, hb.Font(hb.Face(blob))

F800 = load(800)
F500 = load(500)

def outline(runs, font, size, tracking_em=0.0):
    """runs: [(text, color)]. Returns (svg_group_str, width, ascent_cap, descent) in px with baseline at y=0."""
    tt, hbf = font
    upem = tt["head"].unitsPerEm
    scale = size / upem
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    x = 0.0
    parts = []
    full = "".join(t for t, _ in runs)
    buf = hb.Buffer(); buf.add_str(full); buf.guess_segment_properties()
    hb.shape(hbf, buf, {"kern": True, "liga": True})
    infos, poss = buf.glyph_infos, buf.glyph_positions
    # map cluster -> color
    colors = []
    for t, c in runs:
        colors += [c] * len(t)
    paths = {}
    for info, pos in zip(infos, poss):
        name = order[info.codepoint]
        color = colors[info.cluster]
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + pos.x_offset * scale, -pos.y_offset * scale))
        gs[name].draw(tp)
        d = pen.getCommands()
        if d:
            paths.setdefault(color, []).append(d)
        x += pos.x_advance * scale + tracking_em * size
    x -= tracking_em * size  # no trailing tracking
    g = "".join(f'<path fill="{c}" d="{" ".join(ds)}"/>' for c, ds in paths.items())
    cap = tt["OS/2"].sCapHeight * scale
    return g, round(x, 2), cap

# ---------- the mark ----------
# Drawn on a 120 grid. Visible bounds: x 24..104, y 10..110 (84 x 100 incl. string).
def mark(ink, accent, string=True):
    s = (f'<path d="M32 18V102" stroke="{ink}" stroke-width="16" stroke-linecap="round" fill="none"/>'
         f'<path d="M32 18H62L84 44L62 70H32" stroke="{ink}" stroke-width="16" stroke-linejoin="round" fill="none"/>')
    if string:
        s += f'<path d="M66 41Q84 18 102 14" stroke="{accent}" stroke-width="3.5" stroke-linecap="round" fill="none"/>'
    s += f'<circle cx="63" cy="44" r="6" fill="{accent}"/>'
    return s

# Tight box around the full mark (with string): x 23..104, y 9..111
MBOX = (23, 9, 82, 102)
MBOX_NOSTRING = (23, 9, 70, 102)  # x 23..93

def svg_doc(w, h, body, bg=None, title="PolySales"):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<title>{title}</title>{bgr}{body}</svg>\n')

def place_mark(x, y, height, ink, accent, string=True):
    bx, by, bw, bh = MBOX if string else MBOX_NOSTRING
    s = height / bh
    return f'<g transform="translate({x - bx*s:.3f} {y - by*s:.3f}) scale({s:.5f})">{mark(ink, accent, string)}</g>', bw * s

def write(rel, text):
    p = os.path.join(OUT, rel)
    with open(p, "w") as f:
        f.write(text)
    return p

# ---------- marks ----------
for name, ink, acc in (("mark", INK, EMBER), ("mark-white", WHITE, EMBER), ("mark-black", "#000000", "#000000"), ("mark-white-mono", WHITE, WHITE)):
    bx, by, bw, bh = MBOX
    write(f"svg/mark/{name}.svg",
          f'<svg xmlns="http://www.w3.org/2000/svg" width="{bw}" height="{bh}" viewBox="{bx} {by} {bw} {bh}" role="img"><title>PolySales</title>{mark(ink, acc)}</svg>\n')
# 120-grid version (centred square), for code
write("svg/mark/mark-120-grid.svg",
      f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120" role="img"><title>PolySales</title>'
      f'<g transform="translate(-4 0)">{mark(INK, EMBER)}</g></svg>\n')

# ---------- lockups ----------
lockup_ratios = {}

def horizontal(ink, wm_accent, tag_color, with_tag):
    H = 128
    mark_h = 112
    size = 64
    wm, wm_w, cap = outline([(WORDMARK[0], ink), (WORDMARK[1], wm_accent)], F800, size, -0.025)
    gap = 14
    m, mw = place_mark(8, 8, mark_h, ink, EMBER)
    tx = 8 + mw + gap
    if with_tag:
        tg, tg_w, tcap = outline([(TAGLINE, tag_color)], F500, 22, 0.01)
        block_h = cap + 18 + tcap
        top = (H - block_h) / 2
        base1 = top + cap
        base2 = base1 + 18 + tcap
        body = m + f'<g transform="translate({tx:.2f} {base1:.2f})">{wm}</g><g transform="translate({tx+2:.2f} {base2:.2f})">{tg}</g>'
        W = tx + max(wm_w, tg_w + 2) + 8
    else:
        base = H / 2 + cap / 2
        body = m + f'<g transform="translate({tx:.2f} {base:.2f})">{wm}</g>'
        W = tx + wm_w + 8
    return round(W, 2), H, body

def stacked(ink, wm_accent, tag_color, with_tag):
    mark_h = 140
    size = 64
    wm, wm_w, cap = outline([(WORDMARK[0], ink), (WORDMARK[1], wm_accent)], F800, size, -0.025)
    tg, tg_w, tcap = outline([(TAGLINE, tag_color)], F500, 22, 0.01)
    W = max(wm_w, tg_w) + 16
    mw = MBOX[2] * mark_h / MBOX[3]
    m, _ = place_mark((W - mw) / 2, 8, mark_h, ink, EMBER)
    base1 = 8 + mark_h + 32 + cap
    body = m + f'<g transform="translate({(W - wm_w)/2:.2f} {base1:.2f})">{wm}</g>'
    H = base1 + 20
    if with_tag:
        base2 = base1 + 22 + tcap
        body += f'<g transform="translate({(W - tg_w)/2:.2f} {base2:.2f})">{tg}</g>'
        H = base2 + 12
    return round(W, 2), round(H, 2), body

schemes = {"light": (INK, EMBER, MUTED_L, None), "dark": (WHITE, EMBER, MUTED_D, None)}
for kind, fn in (("horizontal", horizontal), ("stacked", stacked)):
    for tag in (False, True):
        for scheme, (ink, acc, muted, _) in schemes.items():
            W, H, body = fn(ink, acc, muted, tag)
            nm = f"lockup-{kind}{'-tagline' if tag else ''}-{scheme}"
            write(f"svg/lockup/{nm}.svg", svg_doc(W, H, body, title="PolySales" + (" · Tag every sale" if tag else "")))
            lockup_ratios[f"{kind}{'-tagline' if tag else ''}"] = (W, H)
        # one-colour versions (receipts, stamps)
        W, H, body = fn("#000000", "#000000", "#000000", tag)
        body = body.replace(EMBER, "#000000")
        write(f"svg/lockup/lockup-{kind}{'-tagline' if tag else ''}-black.svg", svg_doc(W, H, body))

# wordmark alone
for scheme, (ink, acc, muted, _) in schemes.items():
    wm, wm_w, cap = outline([(WORDMARK[0], ink), (WORDMARK[1], acc)], F800, 64, -0.025)
    # descender of y in Poly
    write(f"svg/lockup/wordmark-{scheme}.svg", svg_doc(round(wm_w + 4, 2), 84, f'<g transform="translate(2 {12 + cap:.2f})">{wm}</g>'))

# ---------- icons ----------
def app_icon(size, radius_frac=0.225, full_bleed=False, mark_frac=0.62, string=True):
    r = 0 if full_bleed else size * radius_frac
    bg = f'<rect width="{size}" height="{size}" rx="{r:.2f}" fill="{INK}"/>'
    box = MBOX if string else MBOX_NOSTRING
    mh = size * mark_frac
    mw = box[2] * mh / box[3]
    m, _ = place_mark((size - mw) / 2, (size - mh) / 2, mh, WHITE, EMBER, string)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}"><title>PolySales</title>{bg}{m}</svg>\n'

write("svg/icon/app-icon.svg", app_icon(512))
write("svg/icon/app-icon-maskable.svg", app_icon(512, full_bleed=True, mark_frac=0.46))   # inside the 80% safe zone
write("svg/icon/apple-touch-icon.svg", app_icon(180, full_bleed=True, mark_frac=0.56))
write("svg/icon/favicon.svg", app_icon(64, radius_frac=0.22, mark_frac=0.66, string=False))

# ---------- Open Graph ----------
def og(scheme):
    W, H = 1200, 630
    ink, acc, muted, _ = schemes[scheme]
    bg = INK if scheme == "dark" else GROUND_L
    lw, lh, body = stacked(ink, acc, muted, True)
    s = 1.85
    x = (W - lw * s) / 2
    y = (H - lh * s) / 2
    return svg_doc(W, H, f'<g transform="translate({x:.2f} {y:.2f}) scale({s})">{body}</g>', bg=bg, title="PolySales · Tag every sale")

write("svg/og/og-dark-1200x630.svg", og("dark"))
write("svg/og/og-light-1200x630.svg", og("light"))

# ---------- PNG rendering ----------
def render(svg_rel, png_rel, w, h=None):
    src = os.path.join(OUT, svg_rel)
    dst = os.path.join(OUT, png_rel)
    cmd = ["rsvg-convert", "-w", str(w)] + (["-h", str(h)] if h else []) + ["-o", dst, src]
    subprocess.run(cmd, check=True)
    return dst

pngs = [
    ("svg/icon/app-icon.svg", "png/icon-192.png", 192),
    ("svg/icon/app-icon.svg", "png/icon-512.png", 512),
    ("svg/icon/app-icon-maskable.svg", "png/icon-maskable-192.png", 192),
    ("svg/icon/app-icon-maskable.svg", "png/icon-maskable-512.png", 512),
    ("svg/icon/apple-touch-icon.svg", "png/apple-touch-icon.png", 180),
    ("svg/icon/favicon.svg", "png/favicon-16.png", 16),
    ("svg/icon/favicon.svg", "png/favicon-32.png", 32),
    ("svg/icon/favicon.svg", "png/favicon-48.png", 48),
    ("svg/og/og-dark-1200x630.svg", "png/og-dark-1200x630.png", 1200),
    ("svg/og/og-light-1200x630.svg", "png/og-light-1200x630.png", 1200),
    ("svg/mark/mark.svg", "png/mark-1024.png", None),
    ("svg/lockup/lockup-horizontal-light.svg", "png/lockup-horizontal-light@2x.png", None),
    ("svg/lockup/lockup-horizontal-dark.svg", "png/lockup-horizontal-dark@2x.png", None),
    ("svg/lockup/lockup-stacked-tagline-light.svg", "png/lockup-stacked-tagline-light@2x.png", None),
    ("svg/lockup/lockup-stacked-tagline-dark.svg", "png/lockup-stacked-tagline-dark@2x.png", None),
]
for src, dst, w in pngs:
    if w is None:
        if "mark-1024" in dst:
            subprocess.run(["rsvg-convert", "-h", "1024", "-o", os.path.join(OUT, dst), os.path.join(OUT, src)], check=True)
        else:
            subprocess.run(["rsvg-convert", "-z", "2", "-o", os.path.join(OUT, dst), os.path.join(OUT, src)], check=True)
    else:
        render(src, dst, w)

ico = Image.open(os.path.join(OUT, "png/favicon-48.png"))
ico.save(os.path.join(OUT, "png/favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

json.dump({k: {"width": v[0], "height": v[1], "ratio": round(v[0] / v[1], 4)} for k, v in lockup_ratios.items()},
          open(os.path.join(OUT, "lockup-ratios.json"), "w"), indent=1)
print(json.dumps(lockup_ratios))
