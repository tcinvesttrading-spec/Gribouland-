#!/usr/bin/env python3
"""Range les leçons en clair et leurs dessins dans le robot, une fois son coffre ouvert. Ne remplace jamais un dessin ou une leçon déjà présents.
Usage : installe.py prive"""
import glob, os, shutil, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); P = sys.argv[1]; IM = os.path.join(P, "kit", "images")
assert os.path.isdir(IM) and os.path.isdir(os.path.join(P, "lecons")), "coffre inattendu"
n = 0
for f in sorted(glob.glob(os.path.join(ICI, "images", "*.png"))):
    but = os.path.join(IM, os.path.basename(f))
    if os.path.exists(but): sys.exit("dessin déjà pris : " + os.path.basename(f))
    im = Image.open(f).convert("RGBA"); c = max(im.size); k = Image.new("RGBA", (c, c)); k.paste(im, ((c - im.width) // 2, (c - im.height) // 2)); k.save(but); n += 1      # l'ancien tableau attend des dessins carrés
for f in sorted(glob.glob(os.path.join(ICI, "s[0-9]*.py"))):
    but = os.path.join(P, "lecons", os.path.basename(f))
    if os.path.exists(but): sys.exit("leçon déjà prise : " + os.path.basename(f))
    shutil.copy(f, but); print("leçons ajoutées :", os.path.basename(f))
print(n, "dessins ajoutés")
