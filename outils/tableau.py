#!/usr/bin/env python3
"""Pose le tableau animé (HyperFrames) sur une leçon des 6-12 ans déjà ralentie.
Lit la leçon du robot (script.json : segs, etapes) et son minutage (timing.json), dessine les mots connus, et ne change JAMAIS le texte.
Au moindre doute il s'arrête (code 3) et la vidéo garde l'ancien tableau.
Usage : tableau.py lent.mp4 carte.json script.json timing.json sortie.mp4 [--page DOSSIER]"""
import sys, os, re, json, html, shutil, subprocess, tempfile, unicodedata
from PIL import ImageFont, Image
ICI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tableau")
DESSINS = json.load(open(os.path.join(ICI, "dessins.json")))
LEC = os.path.join(os.path.dirname(os.path.dirname(ICI)), "lecons", "images")      # dessins propres aux leçons (galette, fractions…), en PNG
W, H = 1200, 782; VERSION = "0.10.80"
COUL = {"j": "#ffd92e", "r": "#ff9fd0", "v": "#7ff08f", "b": "#8fd3ff", "o": "#ffb54d", "g": "#cfe6d8", "p": "#d9b0ff"}
def stop(m): print("tableau animé non posé :", m); sys.exit(3)

# ---------- texte ----------
_f = {}
def larg(t, sz, w=600):
    f = _f.setdefault(w, ImageFont.truetype(os.path.join(ICI, f"fredoka-{w}.ttf"), 200)); return f.getlength(t) * sz / 200
def colle(t):
    t = re.sub(r" ([?!:;»])", "\u00a0\\1", t).replace("« ", "«\u00a0"); return re.sub(r" ([+−×÷=]) ", "\u00a0\\1\u00a0", t)
def morceaux(t):
    """« chant[j|ais] » -> [("chant", None), ("ais", "j")]"""
    return [((m.group(2), m.group(1)) if m.group(1) else (m.group(3), None)) for m in re.finditer(r"\[(\w)\|([^\]]*)\]|([^\[]+)", colle(t))]
def nu(t): return "".join(x for x, _ in morceaux(t))
def mots(t):
    """mots insécables : listes de morceaux colorés"""
    out, cur = [], []
    for x, c in morceaux(t):
        for p in re.split(r"( +)", x):
            if not p: continue
            if p.isspace():
                if cur: out.append(cur); cur = []
                if len(p) > 1 and out: out.append([("\u00a0\u00a0", None)])      # grand espace voulu entre deux choix
            else: cur.append((p, c))
    if cur: out.append(cur)
    return out
def lignes(t, sz, maxw, w=600):
    L, cur, cw = [], [], 0; esp = larg(" ", sz, w)
    for m in mots(t):
        mw = sum(sz * 1.5 + 12 if c == "o" and re.fullmatch(r"[.…]+", p) else larg(p, sz, w) for p, c in m)
        if cur and cw + esp + mw > maxw: L.append(cur); cur, cw = [], 0
        cw += (esp if cur else 0) + mw; cur.append(m)
        if mw > maxw: return None
    if cur: L.append(cur)
    return L
def norme(t):
    t = unicodedata.normalize("NFC", nu(t)).lower().replace("’", "'"); return re.sub(r"[^0-9a-zà-ÿœ']+", " ", t).strip()

# ---------- mots dessinés ----------
UN = {"un", "une", "le", "la", "l'", "mon", "ma", "ton", "ta", "son", "sa", "ce", "cet", "cette", "notre", "votre", "leur", "chaque"}
PL = {"des": 3, "les": 3, "mes": 3, "tes": 3, "ses": 3, "ces": 3, "nos": 3, "vos": 3, "leurs": 3, "plusieurs": 3, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5}
def lemme(m):
    for c in (m, m[:-1] if m[-1:] in "sx" else m):
        if c in DESSINS: return c
def dessin(l):
    """« des gât[j|eau][r|x] » -> (dessin, combien, lemme) ; sinon None. Seulement déterminant + nom : jamais de dessin au hasard."""
    t = re.sub(r"\.{2,}|…", "", norme(re.sub(r"\[o\|[.…]+\]", "", l)))
    t = re.sub(r"^l'", "l' ", t); p = t.split()
    if len(p) != 2: return None
    k = lemme(p[1]); n = 1 if p[0] in UN else PL.get(p[0])
    return (DESSINS[k], n, k) if k and n else None

# ---------- minutage ----------
class Temps:
    def __init__(s, carte, timing, segs):
        s.src, s.out, s.fin, s.voix = carte["src"], carte["out"], carte["duree"], carte["voix"]; m = timing.get("marks", {}); s.deb = {}
        for n in segs:
            v = m.get(n)
            if isinstance(v, dict): v = next((v[k] for k in ("t0", "debut", "start", "d", "t") if k in v), None)
            if isinstance(v, (list, tuple)): v = v[0]
            if not isinstance(v, (int, float)): stop(f"minutage absent pour {n}")
            s.deb[n] = float(v)
        o = sorted(s.deb, key=s.deb.get); s.suiv = {a: s.deb[b] for a, b in zip(o, o[1:])}; s.suiv[o[-1]] = s.src[-1]
        # chaque phrase doit tomber sur une vraie prise de parole
        ko = [n for n in o if min(abs(a - s.deb[n]) for a, _ in s.voix) > .6]
        if len(ko) > max(1, len(o) // 12): stop(f"voix et minutage ne collent pas ({len(ko)} phrases)")
        s.segs = segs; s.gr = {n: [(max(a, s.deb[n] - .1), b) for a, b in s.voix if b > s.deb[n] + .05 and a < s.suiv[n] - .05] or [(s.deb[n], s.deb[n] + .5)] for n in o}
    def M(s, t):
        import bisect
        i = min(max(bisect.bisect_right(s.src, t) - 1, 0), len(s.src) - 2); a, b = s.src[i], s.src[i + 1]; u = (t - a) / (b - a) if b > a else 0
        return s.out[i] + (s.out[i + 1] - s.out[i]) * min(1, max(0, u))
    def debut(s, n): return s.M(s.gr[n][0][0])
    def finvoix(s, n): return s.M(s.gr[n][-1][1])
    def quand(s, n, pos):
        """instant (nouvelle vidéo) où Gribi arrive au caractère pos (0..1) de la phrase n"""
        t = s.segs[n]; g = s.gr[n]; bouts = [x for x in re.split(r"(?<=[.,:;!?…])\s+", t) if re.search(r"\w", x)]; c = pos * len(t)
        if len(bouts) == len(g):
            k = 0
            for i, b in enumerate(bouts):
                if c < k + len(b) + 1 or i == len(bouts) - 1: a, e = g[i]; return s.M(a + (e - a) * min(1, max(0, c - k) / max(1, len(b))))
                k += len(b) + 1
        tot = sum(e - a for a, e in g); r = pos * tot
        for a, e in g:
            if r <= e - a: return s.M(a + r)
            r -= e - a
        return s.M(g[-1][1])
    def trouve(s, n, l, apres=-1):
        """position (0..1) où la ligne l est dite dans la phrase n, ou None"""
        t = unicodedata.normalize("NFC", s.segs[n]).lower().replace("’", "'"); idx = [(m.group(), m.start()) for m in re.finditer(r"[0-9a-zà-ÿœ']+", t)]; L = [x for x in norme(l).split() if x]
        if not L: return None
        for taille in ([len(L)] if len(L) <= 2 else [len(L), max(2, len(L) // 2)]):
            for i in range(len(idx) - taille + 1):
                if idx[i][1] / len(t) > apres and [w for w, _ in idx[i:i + taille]] == L[:taille]: return idx[i][1] / len(t)
        return None

# ---------- page ----------
class Page:
    def __init__(s): s.h, s.j, s.n = [], [], 0
    def id(s): s.n += 1; return f"e{s.n}"
    def a(s, x): s.j.append(x)
    def pop(s, i, t, d=.5): s.a(f'tl.fromTo("#{i}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:{d},ease:"back.out(1.9)"}},{t:.2f});')
    def ecrit(s, i, t, d=.5): s.a(f'tl.fromTo("#{i}",{{clipPath:"inset(-25% 100% -25% 0%)"}},{{clipPath:"inset(-25% -6% -25% 0%)",duration:{d:.2f},ease:"power1.inOut"}},{t:.2f});')
    def bond(s, i, t, k=1.3): s.a(f'tl.to("#{i}",{{scale:{k},duration:.16,ease:"power2.out"}},{t:.2f}).to("#{i}",{{scale:1,duration:.34,ease:"back.out(2.5)"}},{t + .16:.2f});')
def ligne_html(P, L, sz, t, dur=None, w=600, fixe=False):
    """Écrit une ligne à la craie ; les fins de mots colorées tombent juste après."""
    o = []; n = sum(len(p) for m in L for p, _ in m); dur = dur or min(1.4, max(.35, n * .045)); av = 0; ph = []
    for m in L:
        x = ""
        for k, (p, c) in enumerate(m):
            i = P.id(); st = f' style="color:{COUL.get(c, "#fff")}"' if c else ""; trou = c == "o" and re.fullmatch(r"[.…]+", p)
            if trou: x += f'<span id="{i}" class="trou" style="width:{sz * 1.5:.0f}px;height:{sz * .95:.0f}px"></span>'; ph.append((i, "pop", av + .1))
            elif c in ("r", "v", "j") and k > 0 and len(p) <= 5: x += f'<b id="{i}" class="bl"{st}>{html.escape(p)}</b>'; ph.append((i, "fin", dur + .15) + (("V",) if c == "v" else ()))
            else: x += f'<span id="{i}" class="bl"{st}>{html.escape(p)}</span>'; ph.append((i, "ec", av, max(.12, dur * len(p) / n), c) + (("V",) if c == "v" else ()))
            av += dur * len(p) / n
        o.append(f'<span class="mot">{x}</span>')
    if fixe: ph = [("pop1",) + q for q in ph if L_vert(q)]
    for q in ph:
        if q[0] == "pop1": P.pop(q[1], t + .35, .45); P.bond(q[1], t + .95, 1.3); continue
        if q[1] == "ec":
            P.ecrit(q[0], t + q[2], q[3])
            if q[4] in ("v", "j", "b", "r"): P.bond(q[0], t + dur + .25, 1.12)
        elif q[1] == "fin": P.pop(q[0], t + q[2], .45); P.bond(q[0], t + q[2] + .6, 1.35)
        else: P.pop(q[0], t + q[2], .4)
    return f'<div class="li" style="font-size:{sz:.0f}px;font-weight:{w}">{" ".join(o)}</div>', t + dur
def L_vert(q): return q[-1] == "V"
def squelette(l): return re.sub(r"\s+", " ", re.sub(r"\[[ov]\|[^\]]*\]", "_", l)).strip()
def style_ligne(l):
    if l.startswith("# "): return l[2:], 1.32, 700
    if l.startswith("- "): return l[2:], .66, 500
    return l, 1.0, 600
def cartes(P, r, sz, t):
    """« [b|ou]  [b|où] » : les réponses au choix deviennent des cartes"""
    m = [x for l in r for x in l if "".join(p for p, _ in x).strip("\u00a0 ")]
    if not 2 <= len(m) <= 4 or not all(len(x) == 1 and x[0][1] == "b" and len(x[0][0]) <= 9 for x in m): return None
    o = []
    for i, x in enumerate(m):
        k = P.id(); P.pop(k, t + i * .25, .45); o.append(f'<span id="{k}" class="carte" style="font-size:{sz * .95:.0f}px;background-color:{["#2f8fd8", "#d6459a", "#7a55d1", "#2f9e6e"][i]}">{html.escape(x[0][0])}</span>')
    return '<div class="rang">' + "".join(o) + "</div>"
PRON = set("je tu il elle on nous vous ils elles ne me te se lui j' m' t' s' n' y en".split())
def dessins_phrase(L):
    """mots dessinables dans des phrases : déterminant + nom connu, jamais après un pronom (« il la porte »)"""
    out = {}
    for l in L:
        m = re.findall(r"l'|[jmtsn]'|[0-9a-zà-ÿœ]+", re.sub(r"\[o\|[.…]+\]", " ", unicodedata.normalize("NFC", l).lower().replace("’", "'")) if "[" not in l else norme(re.sub(r"\[o\|[.…]+\]", " ", l)))
        for i in range(len(m) - 1):
            n = 1 if m[i] in UN else PL.get(m[i]); k = lemme(m[i + 1])
            if n and k and (i == 0 or m[i - 1] not in PRON) and DESSINS[k] not in out: out[DESSINS[k]] = (n, k)
    return [(d, n, k) for d, (n, k) in out.items()][:3]
def bloc(P, L, maxw, maxh, base, quand, ecart=.32, vus=()):
    """Bloc de lignes centré, à la plus grande taille qui tient."""
    T = [style_ligne(l) for l in L]; sz = base
    while True:
        R = [lignes(t, sz * k, maxw, w) for t, k, w in T]
        if all(R) and sum(len(r) * sz * k * 1.22 + sz * ecart for r, (_, k, _) in zip(R, T)) <= maxh: break
        sz *= .95
        if sz < 34: stop("texte trop long pour le tableau")
    # pas de mot tout seul à la ligne si un texte un peu plus petit l'évite
    seul = lambda R: sum(1 for r in R if len(r) > 1 and len(r[-1]) == 1)
    if seul(R):
        for f in (.95, .9, .86, .82):
            R2 = [lignes(t, sz * f * k, maxw, w) for t, k, w in T]
            if all(R2) and seul(R2) == 0 and sz * f > 50: R, sz = R2, sz * f; break
    o = ""
    for r, (_, k, w), t, brut in zip(R, T, quand, L):
        fx = squelette(brut) in vus; ch = cartes(P, r, sz, t)
        if ch: o += f'<div class="para" style="margin-bottom:{sz * ecart:.0f}px">{ch}</div>'; continue
        o += f'<div class="para" style="margin-bottom:{sz * ecart:.0f}px">'
        for x in r:
            h, t2 = ligne_html(P, x, sz * k, t, w=w, fixe=fx); o += h; t = t if fx else t2
        o += "</div>"
    return o
def fich(d): return f"img/{d}.png" if d.startswith("l-") else f"img/{d}.svg"
def images(P, d, n, w, t, fixe=False, h=None):
    """n fois le dessin d ; h donné : cadre w × h, le dessin garde ses proportions"""
    if h:
        a, b = Image.open(os.path.join(LEC, d[2:] + ".png")).size if d.startswith("l-") else (1, 1); f = min(w / a, h / b); i = P.id()
        if not fixe: P.pop(i, t, .45)
        return f'<img id="{i}" class="im" src="{fich(d)}" width="{a * f:.0f}" height="{b * f:.0f}" alt="">'
    o = ""; w2 = w if n == 1 else w * .88
    for k in range(n):
        i = P.id()
        if not fixe: P.pop(i, t + k * .13, .45)
        o += f'<img id="{i}" class="im" src="{fich(d)}" style="object-fit:contain" width="{w2:.0f}" height="{w2:.0f}" alt="">'
    return f'<div class="ims" style="height:{w:.0f}px">{o}</div>'
G = [7]
def alea(): G[0] = G[0] * 16807 % 2147483647; return G[0] / 2147483647
def confettis(P, t, x=600, y=330, n=34):
    import math; o = ""; C = ["#ffd92e", "#ff9fd0", "#8fd3ff", "#8df08a", "#d9b0ff"]
    for k in range(n):
        i = P.id(); an, v = alea() * 6.283, 170 + alea() * 330; dx, dy, ro = math.cos(an) * v, math.sin(an) * v * .75 - 120, alea() * 540 - 270
        o += f'<i id="{i}" class="conf" style="left:{x}px;top:{y}px;background:{C[k % 5]}{"" if k % 3 else ";border-radius:50%"}"></i>'
        P.a(f'tl.fromTo("#{i}",{{x:0,y:0,opacity:0,rotation:0}},{{x:{dx:.0f},y:{dy:.0f},opacity:1,rotation:{ro:.0f},duration:.55,ease:"power3.out"}},{t:.2f}).to("#{i}",{{y:{dy + 300:.0f},opacity:0,rotation:{ro + 200:.0f},duration:1,ease:"power1.in"}},{t + .55:.2f});')
    return o
def rebours(P, t, sec, x, y):
    r = P.id(); o = ""; n = int(round(sec)); P.pop(r, t, .35)
    P.a(f'tl.fromTo("#{r}a",{{strokeDashoffset:0}},{{strokeDashoffset:327,duration:{n},ease:"none"}},{t:.2f});'); P.a(f'tl.to("#{r}",{{scale:0,opacity:0,duration:.25,ease:"back.in(2)"}},{t + n - .02:.2f});')
    for k in range(n):
        i = P.id(); P.a(f'tl.set("#{i}",{{opacity:1}},{t + k:.2f}).set("#{i}",{{opacity:0}},{t + k + .99:.2f});'); P.a(f'tl.fromTo("#{i}",{{scale:1.35}},{{scale:1,duration:.3,ease:"back.out(2)"}},{t + k:.2f});'); o += f'<span id="{i}" class="chif">{n - k}</span>'
    return f'<div id="{r}" class="ring" style="left:{x}px;top:{y}px"><svg width="124" height="124" viewBox="0 0 124 124"><circle cx="62" cy="62" r="52" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="12"/><circle id="{r}a" cx="62" cy="62" r="52" fill="none" stroke="#ffd92e" stroke-width="12" stroke-linecap="round" stroke-dasharray="327" transform="rotate(-90 62 62)"/></svg>{o}</div>'

def scenes(S):
    """regroupe les étapes qui complètent le même contenu (liste qui se remplit, conjugaison)"""
    R = []
    for e in S["etapes"]:
        b = e["tab"]; cle = json.dumps({k: v for k, v in b.items() if k not in ("n", "q", "ici")}, sort_keys=True, ensure_ascii=False)
        if R and R[-1]["cle"] == cle and b["k"] in ("txt", "conj") and "n" in b: R[-1]["et"].append((e["seg"], b))
        else: R.append({"cle": cle, "tab": b, "et": [(e["seg"], b)]})
    return R
def obj_connu(o):
    if o == "etoile": return "glowing-star"
    m = re.fullmatch(r"boule:(\w+)", o or "")
    if m: return f"boule-{m.group(1)}" if os.path.exists(os.path.join(ICI, "img", f"boule-{m.group(1)}.svg")) else None
    m = re.fullmatch(r"img:(\w+)", o or "")
    if m and os.path.exists(os.path.join(LEC, m.group(1) + ".png")): return "l-" + m.group(1)
    k = m and lemme(m.group(1).replace("_", " ")); return DESSINS[k] if k else {"nounours": "teddy-bear"}.get(m and m.group(1))

def famille(o):
    """même dessin à une étape différente : question -> réponse, calcul posé qui avance"""
    for a, b in ((r"^img:", ""), (r"^(cmp|un|eq)q_", r"\1_"), (r"^(pose_.*|cent_25)_\d$", r"\1"), (r"^disc_\d+_(\d+)$", r"disc_\1"), (r"^(f_\d+_\d+)_(bas|haut)$", r"\1")): o = re.sub(a, b, o)
    return o
def dessine(P, sc, T, ordre, prec):
    """contenu d'une scène, ou None si ce type de tableau reste à l'ancienne"""
    b, k, seg = sc["tab"], sc["tab"]["k"], sc["et"][0][0]; t0 = T.debut(seg); tot = sc["a"] + .1; sc["dess"] = set(); vus = set(map(squelette, prec["tab"]["l"])) if prec and prec["ok"] and prec["tab"]["k"] == "txt" == k and sc.get("suite") else set(); q = b.get("q"); hq = 0
    dits = [n for n in ordre[ordre.index(seg):ordre.index(sc["fin"]) + 1]]; txt = " ".join(T.segs[n] for n in dits)
    if k == "titre":
        obj = b.get("obj") or []; bravo = "bravo" in b["t"].lower(); ims = [obj_connu(o) for o in obj]
        if bravo: ims = [x for x in ims if x] or ["glowing-star"]
        elif not all(ims): return None
        o = '<div class="centre">'
        if bravo: o += images(P, ims[0], 1, 190, t0 + .2)
        o += bloc(P, ["# [j|" + b["t"] + "]" if (bravo or len(b["t"]) < 12) else "# " + b["t"]], W - 110, 400, 100, [tot])
        if ims and not bravo: o += '<div class="rang">' + "".join(images(P, x, 1, 330 if x.startswith("l-") and len(ims) < 3 else 190, t0 + .7 + i * .2, h=230 if x.startswith("l-") and len(ims) < 3 else None) for i, x in enumerate(ims[:4])) + "</div>"
        return (confettis(P, t0 + .3) if bravo else "") + o + "</div>"
    if k == "txt":
        L = list(b["l"]); quand = []; pos = -1
        if len(sc["et"]) > 1 or "n" in b:
            vu = 0
            for n, tb in sc["et"]:
                for i in range(vu, min(tb.get("n", len(L)), len(L))): p = T.trouve(n, L[i]); quand.append(T.quand(n, p) if p is not None else T.debut(n) + .1 + .4 * (i - vu))
                vu = max(vu, tb.get("n", len(L)))
            if vu < len(L): return None
        else:
            ti = t0 + .05
            for l in L:
                p = T.trouve(seg, l, pos)
                if p is not None and T.quand(seg, p) >= ti - .1: ti = max(ti, T.quand(seg, p) - .05); pos = p
                quand.append(ti); ti += .45
        quand[0] = min(quand[0], tot)          # jamais de tableau vide
        D = [dessin(l) for l in L]; ob = b.get("obj"); obs = [ob] if isinstance(ob, str) else list(ob or []); ims = [obj_connu(x) for x in obs]
        if not all(ims): return None
        if any(D): ims = [x for x in ims if x not in {d[0] for d in D if d}]
        if q: hq = 130
        # réponse d'une question : on ne réécrit pas tout, seule la bonne lettre tombe
        suite = bool(vus)
        if suite: quand = [t0 if squelette(l) in vus else x for l, x in zip(L, quand)]
        paires = len(L) in (2, 4) and all(D) and all(D[i][1] == 1 and D[i + 1][1] > 1 and D[i][2] == D[i + 1][2] for i in range(0, len(L), 2))
        if paires:
            sz = 84 if len(L) == 4 else 96; o = '<div class="centre">'
            while max(larg(nu(l), sz) for l in L) > 480: sz *= .95
            for i in range(0, len(L), 2):
                f = P.id(); P.a(f'tl.fromTo("#{f}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.3,ease:"power2.out"}},{quand[i + 1] - .15:.2f});'); o += '<div class="paire">'
                for j, cl in ((i, "cel"), (i + 1, "cel large")):
                    o += f'<div class="{cl}">' + images(P, D[j][0], D[j][1], 150 if len(L) == 4 else 200, quand[j]) + ligne_html(P, mots(L[j]), sz, quand[j] + .05)[0] + "</div>"
                    if j == i: o += f'<div id="{f}" class="fl">➜</div>'
                o += "</div>"
            return o + "</div>"
        seuls = [norme(l) for l in L]
        if len(L) >= 5 and all(len(x.split()) == 1 and lemme(x) for x in seuls) and len(L) <= 8:
            o = '<div class="grille">'; hh = 320 if len(L) > 4 else 400
            for l, x, t in zip(L, seuls, quand):
                v = P.id(); P.pop(v, t - .05, .45); o += f'<div id="{v}" class="vig" style="height:{hh}px">' + images(P, DESSINS[lemme(x)], 1, 160, t + .1) + ligne_html(P, mots(l), 62, t + .1)[0] + "</div>"
            return o + "</div>"
        if any(D) and len(L) <= 4:
            hl = min(190, (H - 60 - hq) / len(L)); sz = min(100, hl * .58); o = f'<div class="centre" style="bottom:{hq}px">'
            wi = lambda n: hl * .8 * (.88 if n > 1 else 1) * n + 12 * n
            for l, d in zip(L, D):
                while larg(nu(l), sz * style_ligne(l)[1]) * 1.02 + (wi(d[1]) if d else 0) > W - 130: sz *= .95
            for l, d, t in zip(L, D, quand):
                x, m, w = style_ligne(l); fx = squelette(l) in vus; o += '<div class="rang">' + (images(P, d[0], d[1], hl * .8, t, fixe=fx) if d else "") + ligne_html(P, mots(x), sz * m, t + .05, w=w, fixe=fx)[0] + "</div>"
            o += "</div>"
        elif len(L) > 5:
            m = (len(L) + 1) // 2; o = '<div class="deux">' + "".join(f'<div class="colo">{bloc(P, L[a:z], 540, H - 80 - hq, 84, quand[a:z])}</div>' for a, z in ((0, m), (m, len(L)))) + "</div>"
        else:
            wi = 230 if ims else 0; dp = [] if ims else dessins_phrase(L); hi = 170 if dp else 0
            if dp:                              # le dessin ne vient que s'il laisse un texte bien lisible
                z = 100; T2 = [style_ligne(l) for l in L]
                while z > 40:
                    R = [lignes(t, z * k, W - 110, w) for t, k, w in T2]
                    if all(R) and sum(len(r) * z * k * 1.22 + z * .32 for r, (_, k, _) in zip(R, T2)) <= H - 90 - hq - hi: break
                    z *= .95
                if z < 66: dp, hi = [], 0
            o = f'<div class="centre{" cote" if ims else ""}" style="bottom:{hq}px"><div style="width:{W - 100 - wi}px">' + bloc(P, L, W - 110 - wi, H - 90 - hq - hi, 100, quand, vus=vus) + "</div>"
            if ims: o += images(P, ims[0], 1, 220, t0 + .3, fixe=bool(vus) and ims[0] in prec["dess"]); sc["dess"].add(ims[0])
            if dp:
                o += '<div class="rang">'
                for d, n, kk in dp:
                    p = next((T.trouve(x, kk) for x in dits if T.trouve(x, kk) is not None), None); x = next((x for x in dits if T.trouve(x, kk) is not None), None)
                    o += images(P, d, n if len(dp) == 1 else 1, 160, min(sc["b"] - 1.5, T.quand(x, p)) if x and not suite else t0 + .5, fixe=bool(vus) and d in prec["dess"]); sc["dess"].add(d)
                o += "</div>"
            o += "</div>"
        if suite and "[v|" in " ".join(L) and "bravo" in txt.lower():
            for n in dits:
                p = T.trouve(n, "bravo")
                if p is not None: o = confettis(P, T.quand(n, p)) + o; break
    elif k == "img":
        its = [obj_connu(x) for x in b["it"]]; ici = b.get("ici"); leg = b.get("leg")
        if not all(its) or "n" in b or b.get("num") or len(its) > 8: return None
        hq, hl = 130 * sc["cq"], 150 * sc["cl"]; fx = bool(sc.get("suite") and prec and prec["ok"]); pt = prec["tab"] if fx else {}
        par = min(b.get("par") or 5, 4 if len(its) in (4, 7, 8) else 5); rg = [list(range(i, min(i + par, len(its)))) for i in range(0, len(its), par)]; co = max(map(len, rg)); png = any(x.startswith("l-") for x in its)
        cw, ch = (W - 140) / co - 40, (H - 110 - hq - hl) / len(rg) - 30; lw = min(300 if hl else 340, cw, ch); o = f'<div class="centre" style="bottom:{hq}px">'
        for g in rg:
            o += '<div class="rang">'
            for i in g:
                vu = fx and i < len(pt["it"]); x = images(P, its[i], 1, cw if its[i].startswith("l-") else lw, tot + .15 * i, vu, h=ch if its[i].startswith("l-") else lw) if png else images(P, its[i], 1, lw, tot + .15 * i, vu)
                o += f'<div class="{"ici" if i == ici else "pasici"}">{x}</div>'
                if i == ici and vu: P.bond(f"e{P.n}", t0 + .2, 1.1)
            o += "</div>"
        if leg:
            p = next((T.quand(n, T.trouve(n, leg)) for n in dits if T.trouve(n, leg) is not None), t0 + .3); o += bloc(P, [leg], W - 120, 140, 104, [max(t0 + .3, min(p, sc["b"] - 3.2))], 0, vus={squelette(leg)} if pt.get("leg") == leg else ())
        elif hl: o += f'<div style="height:{hl - 20}px"></div>'
        o += "</div>"
    elif k == "cols":
        C = next((v for v in b.values() if isinstance(v, list) and v and all(isinstance(c, list) and all(isinstance(x, str) for x in c) for c in v)), None)
        if not C or not 2 <= len(C) <= 3: return None
        connus = {"k", "t", "q", "h", "bon", "max"}; cle = next(x for x, v in b.items() if v is C)
        if set(b) - connus - {cle} or b.get("bon") is not None: return None
        t = b.get("t"); tete = b.get("h"); haut = 0; o = ""
        if tete is not None and not (isinstance(tete, list) and len(tete) == len(C) and all(isinstance(x, str) for x in tete)): return None
        if t: haut = 120; o += f'<div class="tete">{bloc(P, [t], W - 100, 100, 76, [tot], 0)}</div>'
        wc = (W - 60 - 24 * (len(C) - 1)) / len(C); o += f'<div class="cols" style="top:{haut + 30}px;bottom:{30 + (130 if q else 0)}px">'; pos = -1; ti = t0 + .35
        for i, c in enumerate(C):
            l = ([f"- {tete[i]}"] if tete else []) + c; qs = []
            for x in l:
                p = T.trouve(seg, style_ligne(x)[0], pos)
                if p is not None and T.quand(seg, p) >= ti: ti = T.quand(seg, p) - .05; pos = p
                qs.append(ti); ti += .4
            z = P.id(); P.a(f'tl.fromTo("#{z}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.4)"}},{max(t0, qs[0] - .3):.2f});')
            o += f'<div id="{z}" class="pan" style="width:{wc:.0f}px">' + bloc(P, l, wc - 60, H - haut - 110 - (130 if q else 0), 88, qs) + "</div>"
        o += "</div>"
    elif k == "conj":
        L = b["l"]
        if set(b) - {"k", "t", "l", "n", "q", "max"} or not all(isinstance(x, list) and len(x) == 3 for x in L): return None
        quand = []; vu = 0
        for n, tb in sc["et"]:
            c = min(tb.get("n", len(L)), len(L))
            for i in range(vu, c): quand.append(T.debut(n) + .05 + (T.finvoix(n) - T.debut(n)) * (i - vu) / max(1, c - vu))
            vu = max(vu, c)
        if vu < len(L): return None
        esp = lambda p: p if p.endswith("'") else p + " "; h = (H - 170) / len(L); sz = min(h * .74, 92)
        while max(larg(esp(p), sz) for p, _, _ in L) + max(larg(r + f, sz, 700) for _, r, f in L) > W - 160: sz *= .95
        g = max(larg(esp(p), sz) for p, _, _ in L); d = max(larg(r + f, sz, 700) for _, r, f in L); x0 = (W - g - d) / 2 + g
        o = f'<div class="tete">{bloc(P, [b["t"]], W - 100, 100, 76, [tot], 0)}</div>'
        for i, ((p, r, f), t) in enumerate(zip(L, quand)):
            y = 140 + i * h; a, z, e = P.id(), P.id(), P.id(); P.ecrit(a, t, .3); P.ecrit(z, t + .25, .35); P.pop(e, t + .7, .45); P.bond(e, t + 1.25, 1.25)
            o += f'<div class="cj" style="top:{y:.0f}px;height:{h:.0f}px;font-size:{sz:.0f}px"><span class="pr" style="left:0;width:{x0:.0f}px;color:{COUL["g"]}"><span id="{a}" class="bl">{html.escape(esp(p)).replace(" ", "&nbsp;")}</span></span><span class="ra" style="left:{x0:.0f}px">' + (f'<span id="{z}" class="bl">{html.escape(r)}</span>' if r else f'<span id="{z}"></span>') + f'<b id="{e}" class="bl" style="color:{COUL["j"]}">{html.escape(f)}</b></span></div>'
    else: return None
    if q:
        att = next((p[2] for p in S["plan"] if p[0] == "att" and p[1] == sc["fin"] + "_pause"), None) or next((p[2] for p in S["plan"] if p[0] == "att" and p[1] == seg + "_pause"), None)
        if not att: return None
        t = T.finvoix(sc["fin"]) + .9; reste = sc["b"] - t - .4
        o += rebours(P, t, max(2, min(att, int(reste))), W - 170, H - 156)
    return o

CSS = """@font-face{font-family:Fredoka;font-weight:500;src:url(fredoka-500.ttf)}@font-face{font-family:Fredoka;font-weight:600;src:url(fredoka-600.ttf)}@font-face{font-family:Fredoka;font-weight:700;src:url(fredoka-700.ttf)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;background:#000}
#root{position:relative;width:1920px;height:1080px;font-family:Fredoka,Montserrat,"DejaVu Sans",sans-serif;font-weight:600;color:#fff}#base{position:absolute;inset:0;width:1920px;height:1080px}
#cadre{position:absolute;left:640px;top:50px;width:1240px;height:822px;border-radius:46px;border:20px solid #a5622b;box-shadow:0 10px 0 #7a4319,0 18px 30px rgba(60,30,10,.35)}
#ard{position:absolute;left:660px;top:70px;width:1200px;height:782px;border-radius:28px;overflow:hidden}
.fond{position:absolute;inset:0;background:radial-gradient(900px 560px at 34% 26%,rgba(255,255,255,.11),rgba(255,255,255,0) 70%),radial-gradient(700px 420px at 84% 88%,rgba(255,255,255,.06),rgba(255,255,255,0) 70%),#0f4d32}
#ombre{position:absolute;inset:0;border-radius:28px;box-shadow:inset 0 0 40px rgba(0,0,0,.38)}
.scene,.cont{position:absolute;inset:0}.centre{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}.cote{flex-direction:row;gap:10px}
.para{text-align:center}.li{line-height:1.22;white-space:nowrap}.mot{display:inline-block;white-space:nowrap}.bl{display:inline-block;white-space:pre}
.ims,.rang{display:flex;align-items:center;justify-content:center;gap:12px}.rang{gap:34px}.paire{display:flex;align-items:center;justify-content:center;gap:16px}.cel{width:440px;text-align:center}.large{width:560px}.fl{width:90px;text-align:center;font-size:76px;color:#ffd92e}
.ici{border-radius:34px;padding:14px;background:rgba(255,217,46,.30);border:5px solid #ffd92e}.pasici{padding:19px}.carte{display:inline-flex;align-items:center;justify-content:center;min-width:1.7em;height:1.5em;padding:0 .35em .12em;border-radius:.32em;font-weight:700;box-shadow:0 9px 0 rgba(0,0,0,.25)}.trou{display:inline-block;border:6px dashed #ffb54d;border-radius:20px;vertical-align:-0.18em;margin:0 6px}
.grille{position:absolute;inset:30px 24px;display:flex;flex-wrap:wrap;justify-content:center;align-content:center;gap:20px}.vig{width:268px;border-radius:30px;background:rgba(255,255,255,.09);border:4px solid rgba(255,255,255,.22);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.deux{position:absolute;inset:30px;display:flex;gap:20px}.colo{flex:1;display:flex;flex-direction:column;justify-content:center}
.tete{position:absolute;left:50px;right:50px;top:28px;text-align:center}.cols{position:absolute;left:30px;right:30px;display:flex;gap:24px}.pan{border-radius:30px;background:rgba(255,255,255,.10);border:4px solid rgba(255,255,255,.2);display:flex;flex-direction:column;justify-content:center}
.cj{position:absolute;left:0;right:0}.pr,.ra{position:absolute;top:0;bottom:0;display:flex;align-items:center;font-weight:700;white-space:pre}.pr{justify-content:flex-end;font-weight:600}
.ring{position:absolute;width:124px;height:124px}.chif{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:700;opacity:0}.conf{position:absolute;width:20px;height:20px;border-radius:5px;opacity:0}
#eponge{position:absolute;left:0;top:-20px;width:150px;height:822px;opacity:0;border-radius:34px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.20) 45%,#ffe27a 46%,#f6bd3a)}"""

def main(video, carte, script, timing, sortie, page=None):
    global S
    S = json.load(open(script)); carte = json.load(open(carte)); timing = json.load(open(timing))
    if S.get("tranche") == "P" or not S.get("etapes"): stop("leçon des petits ou sans étapes : le tableau d'origine est déjà illustré")
    segs = {k: (v[0] if isinstance(v, list) else v) for k, v in S["segs"].items()}; ordre = [p[1] for p in S["plan"] if p[0] == "seg"]
    T = Temps(carte, timing, {n: segs[n] for n in ordre}); SC = scenes(S); D = round(T.fin - .02, 2)
    for i, s in enumerate(SC): s["a"] = 0 if i == 0 else round(T.debut(s["et"][0][0]) - .4, 2)
    for i, s in enumerate(SC):
        s["b"] = SC[i + 1]["a"] if i + 1 < len(SC) else D; s["fin"] = ordre[ordre.index(SC[i + 1]["et"][0][0]) - 1] if i + 1 < len(SC) else ordre[-1]
    for i, s in enumerate(SC[1:], 1):
        p = SC[i - 1]; s["suite"] = p["tab"]["k"] == s["tab"]["k"] == "txt" and bool({squelette(l) for l in p["tab"]["l"] if "_" in squelette(l)} & {squelette(l) for l in s["tab"]["l"]})
        if p["tab"]["k"] == s["tab"]["k"] == "img" and p["tab"].get("par") == s["tab"].get("par"): s["suite"] = [famille(o) for o in p["tab"]["it"]] == [famille(o) for o in s["tab"]["it"]]
    for i, s in enumerate(SC):                  # une suite de dessins garde la même mise en page : rien ne saute
        a = b = i
        while SC[a].get("suite") and SC[a]["tab"]["k"] == "img": a -= 1
        while b + 1 < len(SC) and SC[b + 1].get("suite") and SC[b + 1]["tab"]["k"] == "img": b += 1
        s["cq"], s["cl"] = (any(x["tab"].get(k) for x in SC[a:b + 1]) for k in ("q", "leg"))
    P = Page(); faits = 0; dess = 0; prec = None
    for i, s in enumerate(SC):
        c = dessine(P, s, T, ordre, prec); s["ok"] = c is not None; nom = f"s{i}"; suiv = SC[i + 1] if i + 1 < len(SC) else None
        if c is None:
            prec = s; continue
        faits += 1; dess += c.count("<img")
        P.h.append(f'<div id="{nom}" class="clip scene" data-start="{s["a"]}" data-duration="{s["b"] - s["a"]:.2f}" data-track-index="2" data-layout-allow-overflow><div id="{nom}c" class="cont" data-layout-allow-overflow>{c}</div></div>')
        if suiv and not suiv.get("suite"):     # l'éponge efface, sauf entre une question et sa réponse
            P.a(f'tl.fromTo("#{nom}c",{{clipPath:"inset(0% 0% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 100%)",duration:.38,ease:"none"}},{s["b"] - .43:.2f});')
            P.a(f'tl.fromTo("#eponge",{{x:-190,opacity:1}},{{x:1250,opacity:1,duration:.46,ease:"none",immediateRender:false}},{s["b"] - .47:.2f});')
        prec = s
    # fond du nouveau tableau : absent pendant les scènes gardées à l'ancienne
    fonds = []; i = 0
    while i < len(SC):
        j = i
        while j < len(SC) and SC[j]["ok"] == SC[i]["ok"]: j += 1
        if SC[i]["ok"]: fonds.append(f'<div id="fond{i}" class="clip fond" data-start="{SC[i]["a"]}" data-duration="{SC[j - 1]["b"] - SC[i]["a"]:.2f}" data-track-index="1" data-layout-allow-overlap></div>')
        i = j
    if faits < .7 * len(SC): stop(f"seulement {faits} tableaux sur {len(SC)} dans les types connus")
    d = page or tempfile.mkdtemp(); shutil.copytree(ICI, d, dirs_exist_ok=True); shutil.copy(video, d + "/base.mp4"); nl = "\n"
    for x in set(re.findall(r'src="img/l-(\w+)\.png"', nl.join(P.h))): shutil.copy(os.path.join(LEC, x + ".png"), d + f"/img/l-{x}.png")
    open(d + "/index.html", "w").write(f'<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080"><title>{html.escape(str(S.get("titre", "")))}</title><script src="gsap.min.js"></script><style>{CSS}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080"><video id="base" class="clip" src="base.mp4" data-start="0" data-duration="{D}" data-track-index="0" data-has-audio="true" playsinline></video><div id="ard" data-layout-allow-overflow data-layout-allow-overlap>{"".join(fonds)}{nl.join(P.h)}<div id="eponge" data-layout-allow-overflow data-layout-allow-overlap data-layout-allow-occlusion></div><div id="ombre"></div></div><div id="cadre" data-layout-allow-overlap></div></div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});{nl}{nl.join(P.j)}{nl}window.__timelines["main"]=tl;</script></body></html>')
    json.dump({"id": "gribi", "name": "gribi"}, open(d + "/meta.json", "w")); json.dump({}, open(d + "/hyperframes.json", "w"))
    print(json.dumps({"tableaux": len(SC), "animes": faits, "dessins": dess, "types": [s["tab"]["k"] + ("" if s["ok"] else "*") for s in SC]}))
    if page: return
    env = dict(os.environ, DO_NOT_TRACK="1", HYPERFRAMES_NO_TELEMETRY="1"); hf = ["npx", "--yes", f"hyperframes@{VERSION}"]
    r = subprocess.run(hf + ["check"], cwd=d, env=env, capture_output=True, text=True)
    if r.returncode: print("\n".join(l[:300] for l in (r.stdout + r.stderr).splitlines() if "✗" in l or "Fix:" in l or "Check" in l)[:3000]); stop("contrôle HyperFrames raté")
    r = subprocess.run(hf + ["render", "--fps", "24", "--quality", "looks", "--crf", "20", "--output", d + "/r.mp4"], cwd=d, env=env, capture_output=True, text=True)
    if r.returncode or not os.path.exists(d + "/r.mp4"): print((r.stdout + r.stderr)[-1500:]); stop("rendu raté")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d + "/r.mp4", "-i", video, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", "-shortest", sortie], check=True)
    q = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    if abs(q(sortie) - q(video)) > .3: os.remove(sortie); stop("durée différente")
    shutil.rmtree(d, ignore_errors=True); print("tableau animé posé")
if __name__ == "__main__":
    a = sys.argv[1:]; pg = a[a.index("--page") + 1] if "--page" in a else None; main(*a[:5], pg)
