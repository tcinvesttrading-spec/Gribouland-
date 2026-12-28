#!/usr/bin/env python3
"""Dessins des leçons de la semaine 4 (galette, fractions, tables). Police : outils/tableau/fredoka-700.ttf installée sous le nom « FredokaGras ». Usage : fabrique_images.py icons.json (jeu Fluent Emoji, licence MIT)"""
import cairo, math, os, sys
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images"); S = 512
T = (.17, .13, .2); J = (1, .80, .16); CR = (1, .93, .72); BR = (.76, .47, .16)
C = {"rouge": (.9, .12, .16), "vert": (.13, .62, .24), "jaune": (1, .8, .08), "bleu": (.13, .42, .92), "orange": (1, .52, .08)}
CL = (1, 1, 1); JA = (1, .85, .18); BL = (.56, .83, 1); VE = (.5, .94, .56)
def page(w=S, h=S): im = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(im); c.set_line_join(1); c.set_line_cap(1); return im, c
def fini(im, n): im.write_to_png(f"{O}/{n}.png")
def ecrit(c, t, x, y, z, col=CL, al="c", gras=True):
    c.select_font_face("FredokaGras", 0, 0); c.set_font_size(z); e = c.text_extents(t); w = e.x_advance
    c.move_to(x - (w / 2 if al == "c" else w if al == "d" else 0), y + z * .35); c.set_source_rgb(*col); c.show_text(t); return w
def secteur(c, x, y, r, a, b): c.new_path(); c.move_to(x, y); c.arc(x, y, r, a, b); c.close_path()
def disque(c, x, y, r, a, b, plein=JA, vide=(1, 1, 1, .16), trait=CL, l=7):
    for k in range(b):
        s = -math.pi / 2 + 2 * math.pi * k / b; e = s + 2 * math.pi / b
        if b == 1: c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        else: secteur(c, x, y, r, s, e)
        c.set_source_rgba(*(plein if k < a else vide)); c.fill_preserve(); c.set_source_rgb(*trait); c.set_line_width(l); c.stroke()
def frac(c, a, b, x, y, z, ca=CL, cb=CL):
    w = max(z * .62, z * .62 * max(len(str(a)), len(str(b)))); ecrit(c, str(a), x, y - z * .62, z, ca); ecrit(c, str(b), x, y + z * .62, z, cb)
    c.move_to(x - w * .62, y); c.line_to(x + w * .62, y); c.set_source_rgb(*CL); c.set_line_width(z * .1); c.stroke()
# ---------- galette (petits) ----------
def galette(c, k, n=6, x=256, y=256, r=226, ecart=0):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(.95, .93, .97); c.fill_preserve(); c.set_source_rgb(.72, .7, .78); c.set_dash([16, 16]); c.set_line_width(5); c.stroke(); c.set_dash([])
    for i in range(k):
        s = -math.pi / 2 + 2 * math.pi * i / n; e = s + 2 * math.pi / n; m = (s + e) / 2; X, Y = x + ecart * math.cos(m), y + ecart * math.sin(m)
        g = cairo.RadialGradient(X, Y, 10, X, Y, r); g.add_color_stop_rgb(0, 1, .86, .45); g.add_color_stop_rgb(.8, .96, .68, .22); g.add_color_stop_rgb(1, .80, .47, .12)
        secteur(c, X, Y, r, s, e) if n > 1 else c.arc(X, Y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
        c.set_source_rgba(.62, .34, .08, .55); c.set_line_width(7)
        for q in range(9):
            a = 2 * math.pi * q / 9; c.new_path(); c.arc(X + math.cos(a) * r * .5, Y + math.sin(a) * r * .5, r * .5, a + .2, a + 1.5); c.stroke()
        c.restore(); secteur(c, X, Y, r, s, e) if n > 1 else (c.new_path(), c.arc(X, Y, r, 0, 2 * math.pi)); c.set_source_rgb(*T); c.set_line_width(8); c.stroke()
for k in range(7): im, c = page(); galette(c, k); fini(im, f"galette_{k}")
im, c = page(); galette(c, 1, 1); fini(im, "galette_ronde")
im, c = page(); galette(c, 1, 2); fini(im, "galette_moitie")
# ---------- rond et moitié ----------
def rond(c, col, r=220): c.new_path(); c.arc(256, 256, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(9); c.stroke()
for n, col in C.items(): im, c = page(); rond(c, col); fini(im, f"rond_{n}")
im, c = page(); rond(c, C["bleu"]); c.move_to(256, 8); c.line_to(256, 504); c.set_dash([26, 20]); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke(); fini(im, "rond_coupe")
for n, s in (("moitie_g", 1), ("moitie_d", 0)):
    im, c = page(); c.arc(256 + (110 if s else -110), 256, 220, math.pi / 2, 3 * math.pi / 2) if s else c.arc(256 - 110, 256, 220, -math.pi / 2, math.pi / 2); c.close_path(); c.set_source_rgb(*C["bleu"]); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(9); c.stroke(); fini(im, n)
im, c = page(); c.rectangle(60, 60, 392, 392); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.55, .5, .62); c.set_dash([30, 22]); c.set_line_width(12); c.stroke(); c.set_dash([]); ecrit(c, "?", 256, 256, 300, (.55, .25, .8)); fini(im, "mystere")
# ---------- compter ----------
def etoile(c, x, y, r):
    c.new_path()
    for k in range(10): a = -math.pi / 2 + k * math.pi / 5; q = r if k % 2 == 0 else r * .5; c.line_to(x + q * math.cos(a), y + q * math.sin(a))
    c.close_path(); c.set_source_rgb(*J); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(6); c.stroke()
COU = [(.9, .12, .16), (1, .52, .08), (.13, .62, .24), (.13, .42, .92), (.58, .27, .85)]
for k in range(1, 11):
    im, c = page(); ecrit(c, str(k), 256, 140, 250, COU[(k - 1) % 5]); a = min(k, 5); b = k - a
    for q, (n, y) in enumerate(((a, 330), (b, 440))):
        for i in range(n): etoile(c, 256 + (i - (n - 1) / 2) * 98, y, 46)
    fini(im, f"compte_{k}")
for k in range(1, 11):
    im, c = page(); c.new_path(); c.arc(256, 256, 230, 0, 2 * math.pi); c.set_source_rgb(*COU[(k - 1) % 5]); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(9); c.stroke(); ecrit(c, str(k), 256, 256, 300 if k < 10 else 250, (1, 1, 1)); fini(im, f"nb_{k}")
# ---------- couronne à colorier ----------
def couronne(e):
    im, c = page(); P = [(56, 420), (56, 150), (156, 270), (256, 90), (356, 270), (456, 150), (456, 420)]
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*(J if e >= 2 else (1, 1, 1))); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(11); c.stroke()
    c.move_to(56, 340); c.line_to(456, 340); c.stroke()
    def b(x, y, r, col): c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(8); c.stroke()
    if e >= 3: b(256, 380, 30, C["rouge"])
    if e >= 4: b(140, 380, 24, C["bleu"]); b(372, 380, 24, C["bleu"])
    if e >= 5: [b(x, y, 28, C["vert"]) for x, y in ((56, 140), (256, 78), (456, 140))]
    fini(im, f"couronne_{e}")
[couronne(e) for e in range(1, 6)]
# ---------- dominos (doubles) ----------
PT = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
for k in PT:
    im, c = page(S, 280); c.new_path(); r = 40; x, y, w, h = 12, 12, 488, 256
    for a, X, Y in ((-90, x + w - r, y + r), (0, x + w - r, y + h - r), (90, x + r, y + h - r), (180, x + r, y + r)): c.arc(X, Y, r, math.radians(a), math.radians(a + 90))
    c.close_path(); c.set_source_rgb(1, 1, .97); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(9); c.stroke(); c.move_to(256, 36); c.line_to(256, 244); c.stroke()
    for cx, col in ((134, C["rouge"]), (378, C["bleu"])):
        for i, j in PT[k]: c.new_path(); c.arc(cx + i * 64, 140 + j * 64, 26, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    fini(im, f"domino_{k}")
# ---------- dizaines ----------
def barre(c, x, y, w, h):
    for i in range(10): c.rectangle(x, y + i * h / 10, w, h / 10); c.set_source_rgb(1, .62, .16); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(4); c.stroke()
im, c = page(120, S); barre(c, 16, 8, 88, 496); fini(im, "dizaine")
# ---------- fractions ----------
AB = [(0, 3), (0, 4), (0, 8), (1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4), (1, 8), (4, 4), (2, 5), (3, 5), (4, 5), (1, 6), (5, 6), (2, 7), (5, 7), (3, 8), (5, 8), (8, 8)]
for a, b in AB: im, c = page(); disque(c, 256, 256, 236, a, b); fini(im, f"disc_{a}_{b}")
for a, b in AB:
    if a: im, c = page(820, S); disque(c, 256, 256, 236, a, b); frac(c, a, b, 670, 256, 190, JA, CL); fini(im, f"fr_{a}_{b}")
for a, b in ((1, 2), (3, 4), (2, 3), (5, 8), (4, 4), (5, 6)):
    im, c = page(420, S); frac(c, a, b, 210, 256, 210); fini(im, f"f_{a}_{b}")
    im, c = page(420, S); frac(c, a, b, 210, 256, 210, JA, (.75, .82, .78)); fini(im, f"f_{a}_{b}_haut")
    im, c = page(420, S); frac(c, a, b, 210, 256, 210, (.75, .82, .78), BL); fini(im, f"f_{a}_{b}_bas")
im, c = page()
for k, (s, e) in enumerate(((-90, 20), (20, 60), (60, 200), (200, 270))): secteur(c, 256, 256, 236, math.radians(s), math.radians(e)); c.set_source_rgba(*(JA if k == 1 else (1, 1, 1, .16))); c.fill_preserve(); c.set_source_rgb(*CL); c.set_line_width(7); c.stroke()
fini(im, "inegal")
def compare(a, b, d, e, s, n):
    im, c = page(1100, 620); disque(c, 250, 220, 200, a, b); disque(c, 850, 220, 200, d, e); frac(c, a, b, 250, 530, 84, JA); frac(c, d, e, 850, 530, 84, JA); ecrit(c, s, 550, 225, 210, VE if s != "?" else (1, .71, .3)); fini(im, n)
for a, b, d, e in ((2, 5, 4, 5), (1, 2, 1, 4), (3, 8, 5, 8), (1, 3, 1, 6), (2, 7, 5, 7)):
    compare(a, b, d, e, "<" if a / b < d / e else ">", f"cmp_{a}_{b}_{d}_{e}"); compare(a, b, d, e, "?", f"cmpq_{a}_{b}_{d}_{e}")
for a, b in ((3, 4), (4, 4), (5, 4), (7, 4)):
    for q in ("", "q"):
        im, c = page(1100, 440); n = (a + b - 1) // b; r = 140 if n > 1 else 190
        for i in range(n): disque(c, 160 + i * 300 if n > 1 else 230, 220, r, min(b, a - i * b), b)
        x = 810 if n > 1 else 600; frac(c, a, b, x - 80, 220, 130, JA); s = "<" if a < b else "=" if a == b else ">"; ecrit(c, "?" if q else s, x + 80, 220, 150, (1, .71, .3) if q else VE); ecrit(c, "1", x + 210, 220, 150); fini(im, f"un{q}_{a}_{b}")
# ---------- dixièmes ----------
def bande(c, x, y, w, h, k):
    for i in range(10): c.rectangle(x + i * w / 10, y, w / 10, h); c.set_source_rgba(*(JA if i < k else (1, 1, 1, .16))); c.fill_preserve(); c.set_source_rgb(*CL); c.set_line_width(6); c.stroke()
def dec(a): return f"{a // 10},{a % 10}"
im, c = page(1100, 240); bande(c, 20, 30, 1060, 180, 1); fini(im, "bande_1")
im, c = page(1100, 240); c.rectangle(20, 30, 1060, 180); c.set_source_rgba(1, 1, 1, .16); c.fill_preserve(); c.set_source_rgb(*CL); c.set_line_width(6); c.stroke(); fini(im, "bande_0")
for a in (1, 3, 5, 7, 13, 24):
    n = (a + 9) // 10; H = 130 * n + 250; im, c = page(1100, H)
    for i in range(n): bande(c, 20, 12 + i * 130, 1060, 108, min(10, a - 10 * i))
    y = 130 * n + 130
    if a == 5: frac(c, 1, 2, 200, y, 96, JA); ecrit(c, "=", 340, y, 110); frac(c, 5, 10, 500, y, 96, JA); ecrit(c, "=", 660, y, 110); ecrit(c, "0,5", 840, y, 150, VE)
    else: frac(c, a, 10, 320, y, 100, JA); ecrit(c, "=", 500, y, 110); ecrit(c, dec(a), 720, y, 150, VE)
    fini(im, f"dec_{a}")
def eq(c, a, b, t, x, y, z=130, col=VE): frac(c, a, b, x, y, z * .8, JA); k = .3 if b == 100 else 0; ecrit(c, "=", x + z * (1.15 + k), y, z); ecrit(c, t, x + z * (1.75 + k), y, z * 1.15, col, "g")
def carre(k, L, n, c5=False):
    """k cases sur 100, puis les égalités L = [(haut, bas, « 0,25 »)…]"""
    im, c = page(1230, 520)
    for i in range(10):
        for j in range(10):
            on = (i < 5 and j < 5) if k == 25 else not (i >= 5 and j >= 5) if k == 75 else i * 10 + j < k
            c.rectangle(16 + j * 48, 16 + i * 48, 48, 48); c.set_source_rgba(*(JA if on else (1, 1, 1, .16))); c.fill_preserve(); c.set_source_rgb(*CL); c.set_line_width(3); c.stroke()
    for i, (a, b, t) in enumerate(L): eq(c, a, b, t, 640, 260 + (i - (len(L) - 1) / 2) * 262)
    fini(im, n)
carre(1, [(1, 100, "0,01")], "cent_1"); carre(25, [(25, 100, "0,25")], "cent_25_0"); carre(25, [(25, 100, "0,25"), (1, 4, "0,25")], "cent_25_1"); carre(75, [(75, 100, "0,75"), (3, 4, "0,75")], "cent_75")
im, c = page(720, 800)
for i, (a, b, t) in enumerate(((1, 2, "0,5"), (1, 4, "0,25"), (3, 4, "0,75"))): eq(c, a, b, t, 160, 132 + i * 268)
fini(im, "retiens_dec")
for a, b, t in ((7, 10, "0,7"), (24, 10, "2,4"), (3, 10, "0,3")):
    for q in ("", "q"): im, c = page(900, 400); eq(c, a, b, "?" if q else t, 200, 200, 200, (1, .71, .3) if q else VE); fini(im, f"eq{q}_{a}_{b}")
# ---------- opérations à virgule ----------
def pose(a, b, s, etape, n, d=1):
    """a, b en dixièmes (d=1) ou centièmes (d=2). étape 0 : posée ; 1 : chiffres après la virgule ; 2 : fini"""
    f = 10 ** d; r = a + b if s == "+" else a - b; da, db, dr = (str(v % f).zfill(d) for v in (a, b, r)); ret = {}; re_ = 0
    for k in reversed(range(d)):
        q = int(da[k]) + int(db[k]) + re_ if s == "+" else int(da[k]) - int(db[k]); assert s == "+" or q >= 0; re_ = int(q > 9)
        if re_: ret[k - 1] = 1
    im, c = page(640 + 112 * (d - 1), 640); XU, XV = 300, 385; X = [470 + 112 * k for k in range(d)]; z = 170
    for y, v, dd in ((190, a, da), (350, b, db)):
        ecrit(c, str(v // f), XU, y, z); ecrit(c, ",", XV, y, z, JA); [ecrit(c, dd[k], X[k], y, z) for k in range(d)]
    ecrit(c, "+" if s == "+" else "−", 140, 350, z); c.move_to(80, 450); c.line_to(X[-1] + 80, 450); c.set_source_rgb(*CL); c.set_line_width(10); c.stroke()
    if etape >= 1: [ecrit(c, "1", XU if k < 0 else X[k], 62, 84, (1, .71, .3)) for k in ret]; [ecrit(c, dr[k], X[k], 545, z, VE) for k in range(d)]
    if etape >= 2: ecrit(c, ",", XV, 545, z, JA); ecrit(c, str(r // f), XU, 545, z, VE)
    fini(im, f"{n}_{etape}")
for a, b, s, d in ((24, 13, "+", 1), (38, 15, "+", 1), (46, 12, "-", 1), (27, 16, "+", 1), (59, 24, "-", 1), (14, 25, "+", 1), (375, 150, "+", 2)):
    for e in range(3): pose(a, b, s, e, f"pose_{a}_{'plus' if s == '+' else 'moins'}_{b}", d)
# ---------- emojis (Fluent Emoji, licence MIT) et assemblages ----------
if len(sys.argv) > 1:
    import cairosvg, io, json
    I = json.load(open(sys.argv[1])); 
    def em(k, z=512):
        k = k if k in I["icons"] else I["aliases"][k]["parent"]; svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{z}" height="{z}" viewBox="0 0 32 32">{I["icons"][k]["body"]}</svg>'
        return cairo.ImageSurface.create_from_png(io.BytesIO(cairosvg.svg2png(svg.encode(), output_width=z, output_height=z)))
    def pose_em(c, im, x, y, z): c.save(); c.translate(x, y); c.scale(z / im.get_width(), z / im.get_width()); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    for n, k in dict(pomme="red-apple", fraise="strawberry", cerise="cherries", banane="banana", citron="lemon", grenouille="frog", sapin="evergreen-tree", croissant="croissant", biscuit="cookie", baguette="baguette-bread", crayon="crayon", fusee="rocket", main="raised-hand-light", chocolat="chocolate-bar", etoile="glowing-star").items(): em(k).write_to_png(f"{O}/g_{n}.png")
    ck = em("cookie"); im, c = page(); c.rectangle(0, 0, 256, 512); c.clip(); pose_em(c, ck, 0, 0, 512); fini(im, "biscuit_moitie")
    fu = em("rocket")
    for k in range(0, 11): im, c = page(); ecrit(c, str(k), 150, 256, 300 if k < 10 else 240, COU[k % 5]); pose_em(c, fu, 290, 140, 215); fini(im, f"rebours_{k}")
    cr = em("croissant", 256)
    def assiette(c, x, y, rx, ry): c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(.96, .97, 1); c.fill_preserve(); c.set_source_rgb(.6, .66, .78); c.set_line_width(7); c.stroke()
    im, c = page(1000, 420)
    for x in (250, 750):
        assiette(c, x, 230, 230, 170)
        for i, (dx, dy) in enumerate(((-150, -110), (10, -110), (-70, 20))): pose_em(c, cr, x + dx, 230 + dy, 140)
    fini(im, "partage_3")
    im, c = page(300, 360); c.new_path(); c.move_to(30, 90); c.line_to(270, 90); c.line_to(290, 345); c.line_to(10, 345); c.close_path(); c.set_source_rgb(.86, .68, .44); c.fill_preserve(); c.set_source_rgb(*BR); c.set_line_width(7); c.stroke(); pose_em(c, cr, 20, 10, 140); pose_em(c, cr, 140, 10, 140); c.new_path(); c.move_to(30, 130); c.line_to(273, 130); c.line_to(290, 345); c.line_to(10, 345); c.close_path(); c.set_source_rgb(.86, .68, .44); c.fill(); ecrit(c, "2", 150, 235, 130, (.45, .26, .08)); fini(im, "sachet_2")
    im, c = page(1000, 420)
    for i in range(10): pose_em(c, ck, 20 + (i % 5) * 196, 15 + (i // 5) * 200, 180)
    fini(im, "biscuits_10")
    im, c = page(1000, 420)
    for x in (250, 750):
        assiette(c, x, 215, 235, 190)
        for dx, dy in ((-150, -130), (20, -130), (-65, -60), (-150, 10), (20, 10)): pose_em(c, ck, x + dx, 215 + dy, 128)
    fini(im, "assiettes_5")
    im, c = page(560, 300); c.rectangle(10, 10, 540, 280); c.set_source_rgb(.85, .2, .32); c.fill_preserve(); c.set_source_rgb(*T); c.set_line_width(8); c.stroke()
    for i in range(10): x, y = 70 + (i % 5) * 105, 88 + (i // 5) * 125; c.new_path(); c.arc(x, y, 42, 0, 2 * math.pi); g = cairo.RadialGradient(x - 12, y - 14, 4, x, y, 44); g.add_color_stop_rgb(0, .72, .45, .28); g.add_color_stop_rgb(1, .36, .19, .1); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.2, .1, .05); c.set_line_width(4); c.stroke()
    fini(im, "boite_10")
print(len(os.listdir(O)), "images")
