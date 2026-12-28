"""Essai rapide des leçons en clair : planches des tableaux + voix réécoutée. Usage : essai_lecons.py prive SORTIE n1 n2…"""
import json, os, subprocess, sys
P, O = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); MO = os.path.join(P, "moteur"); sys.path.insert(0, MO); os.makedirs(O, exist_ok=True)
import cairo, lecon, panneau
from PIL import Image
R = {}
for n in map(int, sys.argv[3:]):
    ep = next(e for e in json.load(open(f"{P}/programmes/programme_{'PMG'[n // 1000 - 1]}.json"))["episodes"] if e["n"] == n); S = lecon.construit(n, ep); M = {}; t = 0
    for it in S["plan"]:
        if it[0] == "sil": t += it[1]
        elif it[0] == "att": M[it[1]] = t; t += it[2]; M[it[1] + "_end"] = t
        else: M[it[1]] = t; t += max(.6, len(S["segs"][it[1]][0]) * .075); M[it[1] + "_end"] = t
    T = {"marks": M, "total": t}; pb = [str(x) for x in panneau.verifie_page(S, T, 1920, 1080, False) + panneau.verifie_page(S, T, 1080, 1920, True)]
    for vert in (False, True):
        W, H = (1080, 1920) if vert else (1920, 1080); x, y, w, h = panneau.cadre(vert, 1)[:4]; V = []; ks = list(S["segs"]); a, b = ks.index(S["short_de"]), ks.index(S["short_a"] or ks[-1])
        for e in S["etapes"]:
            if vert and not a <= ks.index(e["seg"]) <= b: continue
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_source_rgb(.8, .85, .9); c.paint(); panneau.dessine(c, S, T, M[e["seg"] + "_end"] + (1 if e["tab"].get("q") else .05), W, H, vert); s.flush()
            V.append(Image.frombuffer("RGBA", (W, H), bytes(s.get_data()), "raw", "BGRA", s.get_stride(), 1).convert("RGB").crop(tuple(int(v) for v in (x, y, x + w, y + h))).resize((300, int(300 * h / w))))
        k = 6; q = V[0].height + 6; pl = Image.new("RGB", (k * 306, (len(V) + k - 1) // k * q), (255, 255, 255)); [pl.paste(v, (i % k * 306, i // k * q)) for i, v in enumerate(V)]; pl.save(f"{O}/{n}_{'short' if vert else 'video'}.jpg", quality=85)
    D = f"/tmp/v{n}"; os.makedirs(D, exist_ok=True); S.update(n=n, short=ep["short"], date=ep["date"], decor_3d="classe" if n > 1999 else "hiver"); json.dump(S, open(D + "/script.json", "w"), ensure_ascii=False)
    J = [subprocess.run([sys.executable, *a], cwd=MO, capture_output=True, text=True) for a in (["voix.py", D, "tts"], ["voix.py", D, "mix"], ["controle.py", D])]
    try: c = json.load(open(D + "/controle.json")); R[n] = {"duree": round(json.load(open(D + "/timing.json"))["total"]), "tableaux": pb, "voix": c["problemes"], "faibles": {k: v for k, v in c["ressemblance_voix"].items() if v < .8}}
    except Exception as e: R[n] = {"tableaux": pb, "echec": str(e), "codes": [j.returncode for j in J], "fin": [j.stderr[-200:] for j in J]}
    print(n, S["titre_youtube"], "|", S["short_titre"], json.dumps(R[n], ensure_ascii=False), flush=True)
json.dump(R, open(O + "/rapport.json", "w"), ensure_ascii=False, indent=1)
