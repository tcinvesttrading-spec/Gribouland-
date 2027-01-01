#!/usr/bin/env python3
"""Met le bon livre sous chaque vidéo en attente : multiplication -> livre Multiplications, etc. (réglages : livres.json)
Usage : livres.py DOSSIER_JOURNAL   (corrige file/*.json) ; livres.py --ligne "TITRE"   (affiche la ligne du livre)"""
import sys, os, re, json, glob
R = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "livres.json"), encoding="utf-8"))
def livre(titre):
    T = [l for l in R["livres"] if re.search(l["titre_contient"], titre, re.I)]
    return T[0] if len(T) == 1 and T[0]["url"] else R["defaut"]          # deux thèmes à la fois ou livre pas encore en ligne : livre par défaut
def ligne(titre): l = livre(titre); return f"📚 {l['nom']} : {l['url']}"
def pose(texte, li):
    if not texte: return texte
    L = [x for x in texte.split("\n") if not x.startswith("📚")]; anc = [i for i, x in enumerate(texte.split("\n")) if x.startswith("📚")]
    i = anc[0] if anc else next((k for k, x in enumerate(L) if x.startswith("#")), len(L))
    return "\n".join(L[:i] + [li] + L[i:])
if __name__ == "__main__":
    if sys.argv[1] == "--ligne": print(ligne(sys.argv[2])); sys.exit(0)
    n = 0
    for f in sorted(glob.glob(os.path.join(sys.argv[1], "file", "*.json"))):
        e = json.load(open(f, encoding="utf-8")); li = ligne(e["title"]); av = (e.get("description"), e.get("facebook_text"))
        [e.__setitem__(k, pose(e[k], li)) for k in ("description", "facebook_text") if e.get(k)]
        if (e.get("description"), e.get("facebook_text")) != av: json.dump(e, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=2); n += 1
    print(n, "fiches mises à jour")
