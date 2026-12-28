"""Semaine 4 (du 4 au 10 janvier 2027), « La galette des rois » : 21 leçons écrites et relues à la main.
Une étape = ce que Gribi dit + ce qu'on voit au tableau. Les dessins sont dans lecons/images (faits par fabrique_images.py)."""
from lecon import *
BRAVO = "Bravo ! À bientôt, les amis !"
def I(*n): return ["img:" + x for x in n]
def fin(L, *o, mot="Tu as bien travaillé. À bientôt, les amis !"): L.dit(mot, titre("Bravo !", *o))
def choix(L, q, its, bon, rep, leg=None, att=4, **k): L.dit(q, img(I(*its), **k), att=att); L.dit(rep, img(I(*its), ici=bon, leg=leg, **k), sil=1.2)
def quiz(L, q, tq, rep, tr, att=6, dq=None, dr=None): L.dit(q, tq, dire=dq, att=att); L.dit(rep, tr, dire=dr, sil=1.4)
def grand(n, leg=None): return img(I(n), leg=leg, max=900)
MOTS = "Un Deux Trois Quatre Cinq Six Sept Huit Neuf Dix".split()

# =============================== P'TITS (2-5 ans) ===============================
def p1022():
    L = Lecon("P", "Avec Gribi, les tout-petits comptent les parts de la galette, de 1 à 6.\nOn compte ensemble, puis ton enfant répond tout seul !", ["compter jusqu'à 6", "galette des rois", "nombres"])
    L.dit("Coucou les amis ! Miam, une galette ! On va compter les parts.", titre("La galette", *I("galette_6")))
    L.dit("Regarde l'assiette. Elle est vide : zéro part.", img(I("galette_0"), leg="0"), sil=1.2); L.short_debut()
    for i, m in enumerate(["Une part", "Deux parts", "Trois parts", "Quatre parts", "Cinq parts", "Six parts"]): L.dit(f"{m} !", img(I(f"galette_{i + 1}"), leg=f"[r|{i + 1}]"), sil=1.4)
    L.dit("La galette est entière ! Elle a six parts."); L.short_fin()
    L.dit("On recommence. Compte avec moi, sur tes doigts.", img(I("g_main")), sil=1.2)
    for i in range(6): L.dit(f"{MOTS[i]} !", img(I(f"galette_{i + 1}"), leg=f"[r|{i + 1}]"), sil=1.2)
    L.dit("À toi ! Combien de parts y a-t-il ?", img(I("galette_3")), att=5); L.dit("Un, deux, trois. Il y a trois parts. Bravo !", img(I("galette_3"), leg="[v|3]"), sil=1.2)
    L.dit("Et maintenant, combien de parts ?", img(I("galette_5")), att=5); L.dit("Un, deux, trois, quatre, cinq. Cinq parts, comme les doigts d'une main !", img(I("galette_5", "g_main"), leg="[v|5]"), sil=1.2)
    L.dit("Et là, combien de parts ?", img(I("galette_2")), att=4); L.dit("Un, deux. Deux parts. Super !", img(I("galette_2"), leg="[v|2]"), sil=1.2)
    choix(L, "Où y a-t-il le plus de parts ?", ["galette_2", "galette_6"], 1, "Ici ! Six parts, c'est plus que deux parts. Bravo !")
    fin(L, *I("galette_6", "gribi_content")); return L
def p1023():
    L = Lecon("P", "Le rond, et la moitié du rond : une première découverte des formes et du partage pour les 2-5 ans.\nAvec un rond, une galette et un biscuit.", ["formes", "rond", "moitié", "partager"])
    L.dit("Coucou les amis ! On découvre le rond, et la moitié du rond.", titre("Le rond", *I("rond_bleu")))
    L.dit("Voici un rond. Il est rond comme une galette.", img(I("rond_bleu", "galette_ronde")), sil=1.2)
    L.dit("Avec ton doigt, dessine un grand rond en l'air.", img(I("rond_bleu")), sil=3.5); L.short_debut()
    L.dit("Regarde ! Je coupe le rond, bien au milieu.", img(I("rond_coupe")), sil=1.2)
    L.dit("J'ai deux morceaux pareils.", img(I("moitie_g", "moitie_d")), sil=1.0)
    L.dit("Chaque morceau s'appelle une moitié.", img(I("moitie_g"), leg="[b|une moitié]"), sil=1.2)
    L.dit("Une moitié, et encore une moitié, ça fait un rond entier !", img(I("rond_bleu"), leg="[b|un rond entier]"), sil=1.4)
    L.dit("Voici une galette entière.", img(I("galette_ronde")))
    L.dit("Je la coupe en deux. Voici la moitié de la galette !", img(I("galette_moitie"), leg="[o|la moitié]"), sil=1.4); L.short_fin()
    choix(L, "Où est le rond entier ?", ["moitie_g", "rond_bleu"], 1, "Il est ici ! C'est le rond entier. Bravo !")
    choix(L, "Où est la moitié de la galette ?", ["galette_moitie", "galette_ronde"], 0, "Elle est ici ! C'est la moitié de la galette. Bravo !")
    choix(L, "Où est la moitié du biscuit ?", ["g_biscuit", "biscuit_moitie"], 1, "Elle est ici ! C'est la moitié du biscuit. Super !")
    L.dit("Tu peux partager ton goûter : une moitié pour toi, une moitié pour un ami !", img(I("biscuit_moitie", "gribi_content")), sil=1.2)
    fin(L, *I("rond_bleu", "gribi_content")); return L
def p1024():
    L = Lecon("P", "On trie les couleurs avec Gribi : rouge, jaune et vert.\nPuis on cherche l'intrus !", ["couleurs", "trier", "rouge jaune vert", "intrus"])
    L.dit("Coucou les amis ! On trie les couleurs : rouge, jaune et vert.", titre("Les couleurs", *I("rond_rouge", "rond_jaune", "rond_vert"))); L.short_debut()
    L.dit("D'abord, le rouge. La pomme est rouge. La fraise est rouge.", img(I("g_pomme", "g_fraise"), leg="[r|rouge]"), sil=1.2)
    L.dit("Ensuite, le jaune. La banane est jaune. Le citron est jaune.", img(I("g_banane", "g_citron"), leg="[j|jaune]"), sil=1.2)
    L.dit("Et voici le vert. La grenouille est verte. Le sapin est vert.", img(I("g_grenouille", "g_sapin"), leg="[v|vert]"), sil=1.2)
    choix(L, "À toi ! Qu'est-ce qui est rouge ?", ["g_banane", "g_fraise", "g_grenouille"], 1, "La fraise ! Elle est rouge. Bravo !"); L.short_fin()
    choix(L, "Qu'est-ce qui est vert ?", ["g_sapin", "g_citron", "g_pomme"], 0, "Le sapin ! Il est vert. Bravo !")
    choix(L, "Qu'est-ce qui est jaune ?", ["g_fraise", "g_grenouille", "g_citron"], 2, "Le citron ! Il est jaune. Super !")
    choix(L, "Attention, il y a un intrus ! Qui n'est pas rouge ?", ["g_pomme", "g_banane", "g_fraise"], 1, "La banane ! Elle est jaune. Elle va avec le citron.", att=5)
    choix(L, "Encore un intrus ! Qui n'est pas vert ?", ["g_grenouille", "g_sapin", "g_pomme"], 2, "La pomme ! Cette pomme est rouge. Bravo !", att=5)
    L.dit("Maintenant, regarde autour de toi. Vois-tu quelque chose de rouge ?", img(I("rond_rouge")), att=7)
    L.dit("Bien cherché ! Et quelque chose de bleu ?", img(I("rond_bleu")), att=7)
    L.dit("Tu as de bons yeux ! Tu sais trier les couleurs.", img(I("rond_rouge", "rond_jaune", "rond_vert", "rond_bleu"), par=4), sil=1.2)
    fin(L, *I("gribi_content")); return L
def p1025():
    L = Lecon("P", "Rouge, jaune, rouge, jaune… et après ? Les suites de couleurs avec Gribi.\nUn jeu de logique tout doux pour les 2-5 ans.", ["suites", "algorithmes maternelle", "couleurs", "logique"])
    R, J, V, B = "rond_rouge", "rond_jaune", "rond_vert", "rond_bleu"
    def suite(q, s, bon, rep): L.dit(q, img(I(*s, "mystere"), par=6), att=5); L.dit(rep, img(I(*s, bon), ici=len(s), par=6), sil=1.4)
    L.dit("Coucou les amis ! On joue avec les suites de couleurs !", titre("Les suites", *I(R, J, R, J))); L.short_debut()
    L.dit("Regarde bien. Rouge, jaune, rouge, jaune.", img(I(R, J, R, J), par=6), sil=1.2)
    L.dit("Ça recommence toujours pareil ! C'est une suite.", sil=1.2)
    suite("Rouge, jaune, rouge, jaune, rouge… Et après ?", [R, J, R, J, R], J, "C'est jaune ! Rouge, jaune, rouge, jaune, rouge, jaune. Bravo !"); L.short_fin()
    suite("Une autre suite. Bleu, vert, bleu, vert, bleu… Et après ?", [B, V, B, V, B], V, "C'est vert ! Bleu, vert, bleu, vert, bleu, vert. Bravo !")
    suite("Avec des fruits, maintenant. Pomme, banane, pomme, banane, pomme… Et après ?", ["g_pomme", "g_banane", "g_pomme", "g_banane", "g_pomme"], "g_banane", "C'est la banane ! Pomme, banane, pomme, banane. Super !")
    suite("Un peu plus difficile. Rouge, rouge, jaune, rouge, rouge… Et après ?", [R, R, J, R, R], J, "C'est jaune ! Deux rouges, un jaune. Deux rouges, un jaune. Bravo !")
    L.dit("Tu peux faire une suite chez toi, avec des cubes ou des crayons.", img(I(R, J, B, R, J, B), par=6), sil=1.2)
    L.dit("Rouge, jaune, bleu, rouge, jaune, bleu !", sil=1.4)
    fin(L, *I(R, J, B)); return L
def p1026():
    L = Lecon("P", "On compte jusqu'à 10, puis à l'envers jusqu'à zéro : la fusée décolle !\nUn jeu de nombres pour les 2-5 ans.", ["compter jusqu'à 10", "compte à rebours", "nombres"])
    L.dit("Coucou les amis ! On compte jusqu'à dix, et après, on compte à l'envers !", titre("Jusqu'à 10 !", *I("g_fusee")))
    L.dit("Compte avec moi, tout doucement.", img(I("g_main")))
    for i in range(10): L.dit(f"{MOTS[i]} !", img(I(f"compte_{i + 1}"), max=700), sil=1.1)
    L.dit("Bravo ! Tu sais compter jusqu'à dix.", sil=1.2); L.short_debut()
    L.dit("Maintenant, on compte à l'envers, pour faire décoller la fusée. Prêt ?", img(I("g_fusee")), sil=1.2)
    for i in range(10, 0, -1): L.dit(f"{MOTS[i - 1]} !", img(I(f"rebours_{i}"), max=700), sil=0.9)
    L.dit("Zéro ! Décollage !", img(I("rebours_0"), max=700), sil=1.6); L.short_fin()
    L.dit("À toi ! Après trois, qu'est-ce qui vient ?", img(I("compte_3", "mystere")), att=5); L.dit("Quatre ! Un, deux, trois, quatre. Bravo !", img(I("compte_3", "compte_4"), ici=1), sil=1.2)
    L.dit("Et après six ?", img(I("compte_6", "mystere")), att=5); L.dit("Sept ! Bravo !", img(I("compte_6", "compte_7"), ici=1), sil=1.2)
    L.dit("À l'envers, maintenant. Deux, un… Et après ?", img(I("rebours_2", "rebours_1", "mystere")), att=5); L.dit("Zéro ! Et la fusée décolle ! Super !", img(I("rebours_2", "rebours_1", "rebours_0"), ici=2), sil=1.2)
    fin(L, *I("g_fusee", "gribi_content")); return L
def p1027():
    L = Lecon("P", "On colorie la couronne des rois avec Gribi : jaune, rouge, bleu, vert.\nPrends une feuille et tes crayons, et fais comme lui !", ["coloriage", "couronne des rois", "galette des rois", "couleurs"])
    L.dit("Coucou les amis ! On colorie la couronne des rois !", titre("La couronne", *I("couronne_5")))
    L.dit("Prends une feuille et tes crayons.", img(I("g_crayon")), sil=1.6); L.short_debut()
    L.dit("Je dessine une couronne, avec trois pointes.", img(I("couronne_1"), max=700), sil=1.6)
    L.dit("Je la colorie en jaune, comme de l'or.", img(I("couronne_2"), max=700), sil=1.6)
    L.dit("Au milieu, j'ajoute un rond rouge.", img(I("couronne_3"), max=700), sil=1.6)
    L.dit("De chaque côté, j'ajoute un rond bleu.", img(I("couronne_4"), max=700), sil=1.6)
    L.dit("Et tout en haut, trois boules vertes. Une, deux, trois !", img(I("couronne_5"), max=700), sil=1.6)
    L.dit("Et voilà ! Quelle belle couronne !", sil=1.6); L.short_fin()
    L.dit("Prends ton temps. Tu peux mettre la vidéo sur pause, pour colorier.", sil=2.5)
    L.dit("Regarde la couronne. De quelle couleur est le rond du milieu ?", img(I("couronne_5"), max=700), att=5); L.dit("Il est rouge ! Bravo !", img(I("couronne_5", "rond_rouge"), ici=1), sil=1.2)
    L.dit("Combien y a-t-il de boules vertes ?", img(I("couronne_5"), max=700), att=5); L.dit("Une, deux, trois. Il y a trois boules vertes. Bravo !", img(I("couronne_5"), leg="[v|3]"), sil=1.2)
    L.dit("Combien y a-t-il de ronds bleus ?", img(I("couronne_5"), max=700), att=5); L.dit("Un, deux. Il y a deux ronds bleus. Super !", img(I("couronne_5"), leg="[b|2]"), sil=1.2)
    L.dit("Toi, tu peux choisir d'autres couleurs. C'est ta couronne !", img(I("couronne_5", "gribi_content")), sil=1.2)
    fin(L, *I("couronne_5")); return L
def p1028():
    L = Lecon("P", "Le grand quiz des P'tits : compter les parts, la moitié, les couleurs, les suites et le compte à rebours.\nTon enfant a le temps de répondre, puis Gribi dit la réponse.", ["quiz maternelle", "galette des rois", "compter", "couleurs"])
    R = ["rond_bleu", "rond_jaune", "rond_bleu", "rond_jaune", "rond_bleu"]
    L.dit("Coucou les amis ! C'est l'heure du grand quiz de la galette !", titre("Le grand quiz", "etoile"))
    L.dit("Il y a cinq questions. Prends ton temps. C'est parti !"); L.short_debut()
    L.dit("Question une. Combien de parts y a-t-il ?", img(I("galette_4")), att=5); L.dit("Un, deux, trois, quatre. Il y a quatre parts. Bravo !", img(I("galette_4"), leg="[v|4]"), sil=1.2)
    choix(L, "Question deux. Où est la moitié de la galette ?", ["galette_ronde", "galette_moitie"], 1, "Elle est ici ! C'est la moitié de la galette. Bravo !")
    choix(L, "Question trois. Cherche l'intrus. Qui n'est pas jaune ?", ["g_banane", "g_citron", "g_fraise"], 2, "La fraise ! Elle est rouge. Bravo !", att=5); L.short_fin()
    L.dit("Question quatre. Bleu, jaune, bleu, jaune, bleu… Et après ?", img(I(*R, "mystere"), par=6), att=5); L.dit("C'est jaune ! Bleu, jaune, bleu, jaune, bleu, jaune. Bravo !", img(I(*R, "rond_jaune"), ici=5, par=6), sil=1.2)
    L.dit("Dernière question. On compte à l'envers. Trois, deux, un… Et après ?", img(I("rebours_3", "rebours_2", "rebours_1", "mystere"), par=4), att=5); L.dit("Zéro ! Décollage ! Bravo !", img(I("rebours_3", "rebours_2", "rebours_1", "rebours_0"), ici=3, par=4), sil=1.2)
    L.dit("Tu as réussi le grand quiz ! À bientôt, les amis !", titre("Bravo !", "etoile", "etoile", "etoile")); return L

# =============================== ÉCOLE (6-8 ans) ===============================
def m2022():
    L = Lecon("M", "Les doubles et les moitiés, avec des dominos et des biscuits.\nLe double de 6, la moitié de 10 : on comprend, on retient, puis on s'entraîne.", ["doubles", "moitiés", "maths CP", "maths CE1", "calcul mental"])
    L.dit("Bonjour les amis ! Aujourd'hui, on apprend les doubles et les moitiés.", titre("Doubles et moitiés", *I("domino_3")))
    L.dit("Le double, c'est deux fois le même nombre.", txt("le double", "[j|2 fois] le même nombre"), sil=1.0); L.short_debut()
    L.dit("Regarde ce domino. 3 points, et encore 3 points.", grand("domino_3"), sil=1.0)
    L.dit("3 plus 3, ça fait 6. Le double de 3, c'est 6.", grand("domino_3", "3 + 3 = [j|6]"), sil=1.2)
    for a in (4, 5, 6): L.dit(f"{a} plus {a}, ça fait {2 * a}. Le double de {a}, c'est {2 * a}.", grand(f"domino_{a}", f"{a} + {a} = [j|{2 * a}]"), sil=1.2)
    L.short_fin()
    L.dit("Maintenant, la moitié. Je partage en 2 parts égales.", txt("la moitié", "partager en [j|2 parts égales]"), sil=1.0)
    L.dit("J'ai 10 biscuits. Je les partage avec un ami.", grand("biscuits_10"), sil=1.0)
    L.dit("Chacun a 5 biscuits. La moitié de 10, c'est 5.", grand("assiettes_5", "la moitié de 10 : [j|5]"), sil=1.2)
    L.dit("L'astuce : le double et la moitié vont ensemble.", txt("le double de 5 : [j|10]", "la moitié de 10 : [j|5]"))
    L.dit("Le double de 5, c'est 10. Donc, la moitié de 10, c'est 5.", sil=1.2)
    L.dit("On retient les doubles.", cols(["1 + 1 = [j|2]", "2 + 2 = [j|4]", "3 + 3 = [j|6]"], ["4 + 4 = [j|8]", "5 + 5 = [j|10]", "6 + 6 = [j|12]"], t="Je retiens"), sil=3.5)
    L.dit("À toi, maintenant !", titre("À toi !"))
    quiz(L, "Quel est le double de 2 ?", txt("le double de 2 : [o|...]"), "2 plus 2, ça fait 4. Le double de 2, c'est 4. Bravo !", txt("le double de 2 : [v|4]", "- 2 + 2 = 4"))
    quiz(L, "Quelle est la moitié de 8 ?", txt("la moitié de 8 : [o|...]"), "4 plus 4, ça fait 8. Donc, la moitié de 8, c'est 4. Bravo !", txt("la moitié de 8 : [v|4]", "- 4 + 4 = 8"))
    quiz(L, "Il y a 6 croissants pour 2 enfants. Ils partagent. Combien pour chacun ?", txt("6 croissants, 2 enfants", "Chacun en a [o|...]."), "Chacun en a 3. La moitié de 6, c'est 3. Bravo !", grand("partage_3", "la moitié de 6 : [v|3]"), att=7)
    quiz(L, "Dernière question. Quel est le double de 10 ?", txt("le double de 10 : [o|...]"), "10 plus 10, ça fait 20. Le double de 10, c'est 20. Bravo !", txt("le double de 10 : [v|20]", "- 10 + 10 = 20"))
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def table(L, t):
    """récite la table : deux tableaux de cinq lignes qui se remplissent"""
    for d in (1, 6):
        l = [f"{k} × {t} = [j|{k * t}]" for k in range(d, d + 5)]
        for i in range(5): k = d + i; L.dit(f"{k} fois {t}, {k * t}.", txt(*l, n=i + 1), dire=f"Une fois {t}, {t}." if k == 1 else None, sil=1.5)
def fois(L, a, t, plus="", mot="Bravo !"): quiz(L, f"{a} fois {t}, ça fait combien ?", txt(f"# {a} × {t} = [o|...]"), f"{a} fois {t}, {a * t}. {plus}{mot}", txt(f"# {a} × {t} = [v|{a * t}]"))
def m2023():
    L = Lecon("M", "La table de 2, tout doucement : on comprend avec des sachets de croissants, on récite ensemble, puis on s'entraîne.", ["table de 2", "tables de multiplication", "maths CE1", "multiplication"])
    L.dit("Bonjour les amis ! Aujourd'hui, on apprend la table de 2.", titre("La table de 2", *I("sachet_2")))
    L.dit("Dans un sachet, il y a 2 croissants.", img(I("sachet_2"), leg="1 × 2 = [j|2]"), sil=1.0)
    L.dit("Avec 2 sachets : 2 plus 2, ça fait 4.", img(I(*["sachet_2"] * 2), leg="2 × 2 = [j|4]"), sil=1.0)
    L.dit("Avec 3 sachets : 2 plus 2 plus 2, ça fait 6.", img(I(*["sachet_2"] * 3), leg="3 × 2 = [j|6]"), sil=1.0)
    L.dit("3 fois 2, c'est plus court que 2 plus 2 plus 2 !", txt("2 + 2 + 2 = 6", "[j|3 × 2] = 6"), sil=1.2)
    L.dit("On dit la table ensemble. Répète après moi.", titre("Répète !")); L.short_debut(); table(L, 2); L.short_fin()
    L.dit("L'astuce : la table de 2, ce sont les doubles.", txt("6 × 2 : le double de 6", "6 + 6 = [j|12]"), sil=1.2)
    L.dit("Et les résultats finissent toujours par 0, 2, 4, 6 ou 8. Ce sont des nombres pairs.", txt("# [j|0  2  4  6  8]", "des nombres pairs"), sil=1.2)
    L.dit("À toi, maintenant !", titre("À toi !"))
    fois(L, 3, 2); fois(L, 5, 2); fois(L, 7, 2, "C'est le double de 7. "); fois(L, 9, 2, "C'est le double de 9. ")
    quiz(L, "Dernière question. Il y a 4 paires de gants. Combien de gants ?", txt("4 paires de gants", "[o|...] gants"), "Dans une paire, il y a 2 gants. 4 fois 2, 8. Il y a 8 gants. Bravo !", txt("4 paires de gants", "[v|8] gants", "- 4 × 2 = 8"), att=7)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def m2024():
    L = Lecon("M", "La table de 5, tout doucement : on compte avec les mains, on récite ensemble, on découvre l'astuce, puis on s'entraîne.", ["table de 5", "tables de multiplication", "maths CE1", "multiplication"])
    L.dit("Bonjour les amis ! Aujourd'hui, on apprend la table de 5.", titre("La table de 5", *I("g_main")))
    L.dit("Dans une main, il y a 5 doigts.", img(I("g_main"), leg="1 × 5 = [j|5]"), sil=1.0)
    L.dit("Avec 2 mains : 5 plus 5, ça fait 10.", img(I(*["g_main"] * 2), leg="2 × 5 = [j|10]"), sil=1.0)
    L.dit("Avec 3 mains : 5 plus 5 plus 5, ça fait 15.", img(I(*["g_main"] * 3), leg="3 × 5 = [j|15]"), sil=1.0)
    L.dit("À chaque fois, j'ajoute 5.", txt("[j|5]  10  15  20  25"), sil=1.2)
    L.dit("On dit la table ensemble. Répète après moi.", titre("Répète !")); L.short_debut(); table(L, 5); L.short_fin()
    L.dit("L'astuce : les résultats finissent toujours par 5 ou par 0.", txt("[j|5]  1[j|0]  1[j|5]  2[j|0]  2[j|5]", "5 ou 0 à la fin"), sil=1.2)
    L.dit("Un 5, un 0, un 5, un 0 : à tour de rôle !", sil=1.2)
    L.dit("À toi, maintenant !", titre("À toi !"))
    fois(L, 2, 5); fois(L, 4, 5); fois(L, 6, 5); fois(L, 8, 5)
    quiz(L, "Dernière question. Une galette coûte 5 euros. Combien coûtent 3 galettes ?", txt("1 galette : 5 €", "3 galettes : [o|...] €"), "3 fois 5, 15. Les 3 galettes coûtent 15 euros. Bravo !", txt("1 galette : 5 €", "3 galettes : [v|15] €", "- 3 × 5 = 15"), att=7)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def m2025():
    L = Lecon("M", "La table de 10, la plus facile de toutes : on compte les dizaines, on récite ensemble, on découvre l'astuce du zéro, puis on s'entraîne.", ["table de 10", "tables de multiplication", "maths CE1", "dizaines"])
    L.dit("Bonjour les amis ! Aujourd'hui, on apprend la table de 10.", titre("La table de 10", *I("boite_10")))
    L.dit("Voici une barre de 10 cubes. C'est une dizaine.", img(I("dizaine"), leg="1 × 10 = [j|10]"), sil=1.0)
    L.dit("Avec 2 barres, j'ai 2 dizaines. Ça fait 20.", img(I(*["dizaine"] * 2), leg="2 × 10 = [j|20]"), sil=1.0)
    L.dit("Avec 3 barres, j'ai 3 dizaines. Ça fait 30.", img(I(*["dizaine"] * 3), leg="3 × 10 = [j|30]"), sil=1.0)
    L.dit("On dit la table ensemble. Répète après moi.", titre("Répète !")); L.short_debut(); table(L, 10); L.short_fin()
    L.dit("L'astuce : quand je multiplie un nombre entier par 10, j'écris un 0 à droite.", txt("4 × 10 = 4[j|0]", "7 × 10 = 7[j|0]"), sil=1.2)
    L.dit("Ça marche aussi avec les grands nombres ! 12 fois 10, 120.", txt("# 12 × 10 = 12[j|0]"), sil=1.2)
    L.dit("À toi, maintenant !", titre("À toi !"))
    fois(L, 5, 10); fois(L, 8, 10); fois(L, 10, 10, "Un 1, et deux zéros. ")
    quiz(L, "Dernière question. Il y a 4 boîtes de 10 chocolats. Combien de chocolats ?", img(I(*["boite_10"] * 4), par=2), "4 fois 10, 40. Il y a 40 chocolats. Bravo !", img(I(*["boite_10"] * 4), par=2, leg="4 × 10 = [v|40]"), att=7)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def m2026():
    L = Lecon("M", "Des petits problèmes à la boulangerie : comment choisir le bon calcul ?\nOn lit, on cherche, on répond. Avec du temps pour réfléchir.", ["problèmes CE1", "multiplication", "maths CE1", "résolution de problèmes"])
    L.dit("Bonjour les amis ! Aujourd'hui, on résout des problèmes à la boulangerie.", titre("À la boulangerie", *I("g_croissant", "g_baguette")))
    M = ["1. Je lis l'histoire.", "2. Je cherche le calcul.", "3. Je réponds."]
    L.dit("Voici la méthode. D'abord, je lis bien l'histoire.", txt(*M, n=1)); L.dit("Ensuite, je cherche le calcul.", txt(*M, n=2)); L.dit("Enfin, je réponds avec une phrase.", txt(*M, n=3), sil=1.2); L.short_debut()
    S = I(*["sachet_2"] * 3)
    L.dit("Gribi achète 3 sachets. Dans chaque sachet, il y a 2 croissants.", img(S), sil=1.0)
    L.dit("Combien de croissants a-t-il ?", sil=1.6)
    L.dit("Le même nombre se répète : 2 plus 2 plus 2. C'est 3 fois 2.", img(S, leg="2 + 2 + 2 = 3 × 2"), sil=1.2)
    L.dit("3 fois 2, 6. Gribi a 6 croissants.", img(S, leg="3 × 2 = [j|6]"), sil=1.2)
    L.dit("L'astuce : quand le même nombre se répète, je multiplie.", txt("5 + 5 + 5 = 15", "[j|3 × 5] = 15"), sil=1.2); L.short_fin()
    L.dit("À toi, maintenant !", titre("À toi !"))
    quiz(L, "Le boulanger prépare 4 boîtes de 10 chocolats. Combien de chocolats ?", img(I(*["boite_10"] * 4), par=2), "10 se répète 4 fois. 4 fois 10, 40. Il y a 40 chocolats. Bravo !", img(I(*["boite_10"] * 4), par=2, leg="4 × 10 = [v|40]"), att=8)
    quiz(L, "Une galette coûte 5 euros. Papa achète 2 galettes. Combien paie-t-il ?", txt("1 galette : 5 €", "2 galettes : [o|...] €"), "2 fois 5, 10. Papa paie 10 euros. Bravo !", txt("1 galette : 5 €", "2 galettes : [v|10] €", "- 2 × 5 = 10"), att=8)
    quiz(L, "Attention, un piège ! Il y a 6 croissants. On en vend 2. Combien en reste-t-il ?", txt("6 croissants", "On en vend 2.", "Il en reste [o|...]."), "Ici, rien ne se répète. On enlève ! 6 moins 2, 4. Il en reste 4. Bravo !", txt("6 croissants", "On en vend 2.", "Il en reste [v|4].", "- 6 − 2 = 4"), att=8)
    quiz(L, "Dernier problème. 2 enfants partagent 10 biscuits. Combien pour chacun ?", grand("biscuits_10"), "La moitié de 10, c'est 5. Chacun a 5 biscuits. Bravo !", grand("assiettes_5", "la moitié de 10 : [v|5]"), att=8)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def m2027():
    L = Lecon("M", "Un coloriage magique avec les tables de 2, 5 et 10 : je calcule, puis je colorie.\nDessine un rond avec six bandes, et joue avec Gribi !", ["coloriage magique", "tables de multiplication", "CE1", "maths CE1"])
    Z = [(2, 5), (2, 10), (5, 2), (4, 5), (1, 10), (10, 2)]; M = [[f"{a} × {b}", "rouge" if a * b == 10 else "bleu"] for a, b in Z]
    L.dit("Bonjour les amis ! Aujourd'hui, c'est coloriage magique, avec les tables de 2, de 5 et de 10 !", titre("Coloriage magique", "boule:rouge", "boule:bleu"))
    L.dit("Je calcule. Si je trouve 10, je colorie en rouge. Si je trouve 20, je colorie en bleu.", cols(["je trouve 10", "[r|rouge]"], ["je trouve 20", "[b|bleu]"]), sil=1.4)
    L.dit("Tu peux dessiner le même ballon sur ta feuille, avec six bandes.", mag(M, 0), sil=1.4); L.short_debut()
    for i, ((a, b), o) in enumerate(zip(Z, ["Première", "Deuxième", "Troisième", "Quatrième", "Cinquième", "Dernière"])):
        r = a * b; L.dit(f"{o} bande : {a} fois {b}. Est-ce 10, ou 20 ?", mag(M, i, i), dire=f"{o} bande : {'une' if a == 1 else a} fois {b}. Est-ce 10, ou 20 ?", att=5)
        L.dit(f"{a} fois {b}, {r}. Je colorie en {M[i][1]} !", mag(M, i + 1), dire=f"Une fois {b}, {r}. Je colorie en {M[i][1]} !" if a == 1 else None, sil=1.2)
        if i == 2: L.short_fin()
    L.dit("Et voilà ! C'est un beau ballon rayé, rouge et bleu. Bravo !", mag(M, 6), sil=1.6)
    L.dit("Regarde : 2 fois 5, et 5 fois 2, c'est pareil !", txt("2 × 5 = [j|10]", "5 × 2 = [j|10]"), sil=1.4)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def m2028():
    L = Lecon("M", "Le grand quiz de Gribi : les doubles, les tables de 2, de 5 et de 10, et un petit problème.\nTon enfant a le temps de réfléchir, puis Gribi explique.", ["quiz", "tables de multiplication", "doubles", "maths CE1"])
    L.dit("Bonjour les amis ! C'est l'heure du grand quiz !", titre("Le grand quiz", "etoile"))
    L.dit("Il y a cinq questions. Prends ton temps pour réfléchir. C'est parti !"); L.short_debut()
    quiz(L, "Question une. Quel est le double de 6 ?", txt("le double de 6 : [o|...]"), "6 plus 6, ça fait 12. Bravo !", txt("le double de 6 : [v|12]", "- 6 + 6 = 12"))
    quiz(L, "Question deux. 8 fois 2, ça fait combien ?", txt("# 8 × 2 = [o|...]"), "C'est le double de 8. 8 fois 2, 16. Bravo !", txt("# 8 × 2 = [v|16]", "- 8 + 8 = 16"))
    quiz(L, "Question trois. 7 fois 5, ça fait combien ?", txt("# 7 × 5 = [o|...]"), "7 fois 5, 35. Le résultat finit bien par 5. Bravo !", txt("# 7 × 5 = [v|35]")); L.short_fin()
    quiz(L, "Question quatre. 9 fois 10, ça fait combien ?", txt("# 9 × 10 = [o|...]"), "J'écris un 0 à droite du 9. 9 fois 10, 90. Bravo !", txt("# 9 × 10 = [v|90]"))
    quiz(L, "Dernière question. Il y a 4 sachets de 2 croissants. Combien de croissants ?", img(I(*["sachet_2"] * 4), par=4), "2 se répète 4 fois. 4 fois 2, 8. Il y a 8 croissants. Bravo !", img(I(*["sachet_2"] * 4), par=4, leg="4 × 2 = [v|8]"), att=7)
    L.dit("Combien as-tu de bonnes réponses ? Bravo ! À bientôt, les amis !", titre("Bravo !", "etoile", "etoile", "etoile")); return L

# =============================== GRANDS (9-12 ans) ===============================
def g3022():
    L = Lecon("G", "Les fractions expliquées avec une galette : un demi, un quart, trois quarts.\nNumérateur, dénominateur : l'astuce pour ne plus les mélanger. Avec des exercices et du temps pour réfléchir.", ["fractions", "numérateur dénominateur", "maths CM1", "maths CM2"])
    L.dit("Bonjour les amis ! Aujourd'hui, on découvre les fractions, avec une galette.", titre("Les fractions", *I("disc_3_4")))
    L.dit("Je coupe la galette en 2 parts égales. Une part, c'est un demi.", grand("fr_1_2"), sil=1.0)
    L.dit("Je la coupe en 4 parts égales. Une part, c'est un quart.", grand("fr_1_4"), sil=1.0)
    L.dit("Et si je prends 3 parts ? C'est trois quarts.", grand("fr_3_4"), sil=1.0)
    L.dit("Attention : ici, les parts ne sont pas égales. Je ne peux pas dire un quart !", img(I("inegal"), leg="[r|parts inégales]"), sil=1.2); L.short_debut()
    L.dit("Une fraction s'écrit avec deux nombres.", img(I("f_3_4")))
    L.dit("En bas, c'est le dénominateur : en combien de parts égales je coupe.", img(I("f_3_4_bas"), leg="[b|dénominateur]"), sil=1.0)
    L.dit("En haut, c'est le numérateur : combien de parts je prends.", img(I("f_3_4_haut"), leg="[j|numérateur]"), sil=1.0)
    L.dit("L'astuce : dénominateur commence par un d, comme dessous !", txt("[b|d]énominateur", "[b|d]essous"), dire="L'astuce : dénominateur commence par un D, comme dessous !", sil=1.2); L.short_fin()
    L.dit("Pour lire : un demi, un tiers, un quart. Ensuite, c'est régulier : un cinquième, un sixième.", txt("un demi, un tiers, un quart", "un cinqu[j|ième], un six[j|ième]"), sil=1.2)
    L.dit("Quand je prends toutes les parts, j'ai la galette entière. 4 quarts, c'est égal à 1.", grand("fr_4_4", "= [j|1]"), sil=1.2)
    L.dit("À toi, maintenant !", titre("À toi !"))
    quiz(L, "Quelle fraction de la galette est coloriée ?", img(I("disc_2_3")), "3 parts égales, et 2 parts coloriées. C'est deux tiers. Bravo !", grand("fr_2_3"), att=8)
    quiz(L, "Et ici, quelle fraction est coloriée ?", img(I("disc_5_8")), "8 parts égales, et 5 parts coloriées. C'est cinq huitièmes. Bravo !", grand("fr_5_8"), att=8)
    quiz(L, "Dernière question. Dans cinq sixièmes, quel est le dénominateur ?", img(I("f_5_6")), "C'est 6, le nombre du dessous. La galette est coupée en 6 parts égales. Bravo !", img(I("f_5_6_bas"), leg="[b|dénominateur : 6]"), att=7)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def g3023():
    L = Lecon("G", "Comment comparer des fractions ? Même dénominateur, même numérateur, ou comparaison avec 1 : trois cas, trois astuces.\nAvec des exercices et du temps pour réfléchir.", ["comparer des fractions", "fractions", "maths CM1", "maths CM2"])
    L.dit("Bonjour les amis ! Aujourd'hui, on compare des fractions.", titre("Comparer des fractions", *I("disc_1_2", "disc_1_4")))
    L.dit("Premier cas : le même dénominateur. Deux cinquièmes, et quatre cinquièmes.", grand("cmpq_2_5_4_5"), sil=1.0)
    L.dit("Les parts ont la même taille. Je compare seulement les nombres du haut.", sil=1.0)
    L.dit("4 est plus grand que 2. Donc, quatre cinquièmes est la plus grande fraction.", grand("cmp_2_5_4_5"), sil=1.2); L.short_debut()
    L.dit("Deuxième cas : le même numérateur. Un demi, et un quart.", grand("cmpq_1_2_1_4"), sil=1.0)
    L.dit("Attention au piège ! 4 est plus grand que 2. Mais un quart est plus petit qu'un demi !", grand("cmp_1_2_1_4"), sil=1.2)
    L.dit("Plus je coupe de parts, plus les parts sont petites.", sil=1.4); L.short_fin()
    L.dit("Troisième cas : je compare avec 1, la galette entière.", grand("fr_4_4", "= [j|1]"), sil=1.0)
    L.dit("Trois quarts : le haut est plus petit que le bas. C'est plus petit que 1.", grand("un_3_4"), sil=1.2)
    L.dit("Cinq quarts : le haut est plus grand que le bas. C'est plus grand que 1.", grand("un_5_4"), sil=1.2)
    L.dit("On retient. Même dénominateur : le plus grand numérateur gagne.", cols(["même bas :", "le plus [j|grand]", "haut gagne"], ["même haut :", "le plus [j|petit]", "bas gagne"], t="Je retiens"), sil=1.0)
    L.dit("Même numérateur : le plus petit dénominateur gagne.", sil=1.8)
    L.dit("À toi, maintenant !", titre("À toi !"))
    quiz(L, "Quelle est la plus grande fraction : trois huitièmes, ou cinq huitièmes ?", grand("cmpq_3_8_5_8"), "Le dénominateur est le même, et 5 est plus grand que 3. C'est cinq huitièmes. Bravo !", grand("cmp_3_8_5_8"), att=7)
    quiz(L, "Quelle est la plus grande fraction : un tiers, ou un sixième ?", grand("cmpq_1_3_1_6"), "C'est un tiers ! Quand je coupe en 3, les parts sont plus grandes que quand je coupe en 6. Bravo !", grand("cmp_1_3_1_6"), att=7)
    quiz(L, "Dernière question. Sept quarts : plus petit que 1, ou plus grand que 1 ?", grand("unq_7_4"), "7 est plus grand que 4. Donc, sept quarts est plus grand que 1. Bravo !", grand("un_7_4"), att=7)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def g3024():
    L = Lecon("G", "Des fractions aux nombres décimaux : dixièmes, centièmes, un demi, un quart, trois quarts.\nOn voit, on comprend, on retient, puis on s'entraîne.", ["nombres décimaux", "fractions décimales", "dixièmes centièmes", "maths CM1", "maths CM2"])
    L.dit("Bonjour les amis ! Aujourd'hui, on passe des fractions aux nombres à virgule.", titre("Fractions et décimaux")); L.short_debut()
    L.dit("Je coupe une bande en 10 parts égales. Une part, c'est un dixième.", grand("bande_1"), sil=1.0)
    L.dit("Un dixième, ça s'écrit aussi 0 virgule 1.", grand("dec_1"), sil=1.2)
    L.dit("3 dixièmes, c'est 0 virgule 3.", grand("dec_3"), sil=1.2)
    L.dit("Juste après la virgule, c'est le chiffre des dixièmes.", txt("# 0,[j|3]", "[j|3 dixièmes]"), sil=1.2); L.short_fin()
    L.dit("Et 13 dixièmes ? C'est une bande entière, et encore 3 dixièmes. Donc, 1 virgule 3.", grand("dec_13"), sil=1.2)
    L.dit("5 dixièmes, c'est la moitié de la bande. Un demi, c'est 0 virgule 5.", grand("dec_5"), sil=1.2)
    L.dit("Maintenant, je coupe un carré en 100 cases. Une case, c'est un centième : 0 virgule 0 1.", grand("cent_1"), dire="Maintenant, je coupe un carré en 100 cases. Une case, c'est un centième : zéro virgule zéro un.", sil=1.2)
    L.dit("25 centièmes, c'est 0 virgule 25.", grand("cent_25_0"), sil=1.0)
    L.dit("Regarde : c'est un quart du carré ! Un quart, c'est 0 virgule 25.", grand("cent_25_1"), sil=1.2)
    L.dit("Et trois quarts, c'est 75 centièmes : 0 virgule 75.", grand("cent_75"), sil=1.2)
    L.dit("On retient. Un demi, 0 virgule 5. Un quart, 0 virgule 25. Trois quarts, 0 virgule 75.", img(I("retiens_dec"), max=700), sil=2.0)
    L.dit("À toi, maintenant !", titre("À toi !"))
    quiz(L, "Comment s'écrit 7 dixièmes, avec une virgule ?", grand("eqq_7_10"), "7 dixièmes, c'est 0 virgule 7. Bravo !", grand("eq_7_10"), att=7)
    quiz(L, "Et 24 dixièmes ?", grand("eqq_24_10"), "20 dixièmes, c'est 2 bandes entières. Il reste 4 dixièmes. Donc, 2 virgule 4. Bravo !", grand("dec_24"), att=8)
    quiz(L, "Dernière question. 0 virgule 75, c'est un quart, un demi, ou trois quarts ?", txt("# 0,75", "[b|un quart], [b|un demi] ou [b|trois quarts] ?"), "C'est trois quarts ! 75 cases sur 100. Bravo !", grand("cent_75"), att=7)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def g3025():
    L = Lecon("G", "Additionner et soustraire des nombres décimaux : la virgule sous la virgule !\nAvec une retenue, avec un zéro à ajouter, puis des exercices à faire sur une feuille.", ["nombres décimaux", "addition posée", "soustraction posée", "maths CM1", "maths CM2"])
    P = lambda n, e: img(I(f"pose_{n}_{e}"), max=900)
    L.dit("Bonjour les amis ! Aujourd'hui, on additionne et on soustrait des nombres à virgule.", titre("Calculer avec des virgules")); L.short_debut()
    L.dit("La règle d'or : la virgule sous la virgule !", txt("La règle d'or :", "la [j|virgule] sous la [j|virgule]"), sil=1.0)
    L.dit("2 virgule 4, plus 1 virgule 3. J'aligne les virgules.", P("24_plus_13", 0), sil=1.0)
    L.dit("Je commence par la droite. 4 plus 3, 7.", P("24_plus_13", 1), sil=1.0)
    L.dit("J'écris la virgule. Puis, 2 plus 1, 3. Le résultat est 3 virgule 7.", P("24_plus_13", 2), sil=1.4); L.short_fin()
    L.dit("Maintenant, avec une retenue. 3 virgule 8, plus 1 virgule 5.", P("38_plus_15", 0), sil=1.0)
    L.dit("8 plus 5, 13. J'écris 3, et je retiens 1.", P("38_plus_15", 1), sil=1.2)
    L.dit("3 plus 1, 4. Plus la retenue, 5. Le résultat est 5 virgule 3.", P("38_plus_15", 2), sil=1.4)
    L.dit("Et s'il manque un chiffre ? J'ajoute un zéro. 1 virgule 5, c'est pareil que 1 virgule 50.", txt("# 1,5 = 1,5[j|0]"), sil=1.2)
    L.dit("Exemple : 3 virgule 75, plus 1 virgule 5.", P("375_plus_150", 0), sil=1.0)
    L.dit("5 plus 0, 5. 7 plus 5, 12. J'écris 2, et je retiens 1.", P("375_plus_150", 1), sil=1.2)
    L.dit("3 plus 1, 4. Plus la retenue, 5. Le résultat est 5 virgule 25.", P("375_plus_150", 2), sil=1.4)
    L.dit("Pour soustraire, c'est la même règle. 4 virgule 6, moins 1 virgule 2.", P("46_moins_12", 0), sil=1.0)
    L.dit("6 moins 2, 4.", P("46_moins_12", 1), sil=1.0)
    L.dit("La virgule. Puis, 4 moins 1, 3. Le résultat est 3 virgule 4.", P("46_moins_12", 2), sil=1.4)
    L.dit("À toi, maintenant ! Prends une feuille et un crayon.", titre("À toi !"), sil=1.6)
    quiz(L, "Calcule 2 virgule 7, plus 1 virgule 6.", P("27_plus_16", 0), "7 plus 6, 13. J'écris 3, je retiens 1. 2 plus 1, plus 1, 4. Le résultat est 4 virgule 3. Bravo !", P("27_plus_16", 2), att=10)
    quiz(L, "Dernier calcul. 5 virgule 9, moins 2 virgule 4.", P("59_moins_24", 0), "9 moins 4, 5. Puis, 5 moins 2, 3. Le résultat est 3 virgule 5. Bravo !", P("59_moins_24", 2), att=10)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def g3026():
    L = Lecon("G", "Des problèmes à la boulangerie avec des euros et des centimes : le prix total, la monnaie rendue, le partage.\nAvec l'astuce pour rendre la monnaie de tête.", ["problèmes CM1", "monnaie", "euros et centimes", "maths CM2"])
    L.dit("Bonjour les amis ! Aujourd'hui, on résout des problèmes à la boulangerie.", titre("À la boulangerie", *I("g_baguette", "g_croissant")))
    L.dit("À savoir : dans 1 euro, il y a 100 centimes.", txt("# 1 € = [j|100 centimes]"), sil=1.0)
    L.dit("1 euro 20, ça s'écrit avec une virgule : 1 euro, virgule, 20 centimes.", txt("# 1,20 €", "1 euro et 20 centimes"), sil=1.2)
    L.dit("Premier problème. Une baguette coûte 1 euro 20. J'en achète 2. Combien je paie ?", txt("1 baguette : 1,20 €", "2 baguettes : [o|......]"), sil=1.8)
    L.dit("1 euro 20, plus 1 euro 20, ça fait 2 euros 40.", txt("1 baguette : 1,20 €", "2 baguettes : [v|2,40 €]"), sil=1.4); L.short_debut()
    L.dit("Je donne 5 euros au boulanger. J'ai acheté pour 2 euros 40. Combien me rend-il ?", txt("je donne : 5 €", "je dois : 2,40 €"), sil=1.4)
    A = ["de 2,40 € à 3 € : [j|0,60 €]", "de 3 € à 5 € : [j|2 €]"]
    L.dit("L'astuce : je complète. De 2 euros 40 à 3 euros, il manque 60 centimes.", txt(*A, n=1), sil=1.0)
    L.dit("De 3 euros à 5 euros, il manque 2 euros.", txt(*A, n=2), sil=1.0)
    L.dit("2 euros, plus 60 centimes : il me rend 2 euros 60.", txt("il me rend : [v|2,60 €]"), sil=1.4); L.short_fin()
    L.dit("À toi, maintenant !", titre("À toi !"))
    quiz(L, "Un croissant coûte 1 euro 10. Combien coûtent 3 croissants ?", txt("1 croissant : 1,10 €", "3 croissants : [o|......]"), "3 fois 1 euro, 3 euros. 3 fois 10 centimes, 30 centimes. Ça fait 3 euros 30. Bravo !", txt("1 croissant : 1,10 €", "3 croissants : [v|3,30 €]"), att=9)
    quiz(L, "Une galette coûte 12 euros. 4 amis partagent le prix. Combien paie chacun ?", txt("12 € pour 4 amis", "Chacun paie [o|...] €."), "12 divisé par 4, 3. Chacun paie 3 euros. Bravo !", txt("12 € pour 4 amis", "Chacun paie [v|3] €.", "- 12 ÷ 4 = 3"), att=9)
    quiz(L, "Dernier problème. Une galette a 8 parts. On en mange 5. Quelle fraction de la galette reste-t-il ?", img(I("disc_8_8")), "8 moins 5, il reste 3 parts sur 8. C'est trois huitièmes. Bravo !", grand("fr_3_8"), att=9)
    L.dit("On retient : je lis bien, je cherche le calcul, et je vérifie ma réponse.", txt("Je lis bien.", "Je cherche le calcul.", "Je vérifie ma réponse."), sil=1.4)
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def g3027():
    L = Lecon("G", "Le défi des fractions : colorie la bonne part !\nPrends une feuille, dessine un rond, partage-le, et colorie comme Gribi.", ["fractions", "exercices fractions", "coloriage", "maths CM1"])
    L.dit("Bonjour les amis ! Aujourd'hui, c'est le défi des fractions : colorie la bonne part !", titre("Le défi des fractions", *I("disc_2_3")))
    L.dit("Prends une feuille et un crayon. À chaque défi, tu dessines un rond, tu le partages, et tu le colories.", img(I("g_crayon")), sil=1.4)
    L.dit("Rappel. Le nombre du bas : en combien de parts je coupe.", img(I("f_2_3_bas"), leg="je coupe [b|en 3]"), sil=1.0)
    L.dit("Le nombre du haut : combien de parts je colorie.", img(I("f_2_3_haut"), leg="je colorie [j|2 parts]"), sil=1.2); L.short_debut()
    def defi(q, b, a, n, rep, leg=None): L.dit(q, img(I(f"disc_0_{b}", f"f_{n}")), att=9); L.dit(rep, img(I(f"disc_{a}_{b}", f"f_{n}"), leg=leg), sil=1.6)
    defi("Premier défi : colorie deux tiers.", 3, 2, "2_3", "3 parts égales, et j'en colorie 2. Voilà deux tiers. Bravo !")
    defi("Deuxième défi : colorie trois quarts.", 4, 3, "3_4", "4 parts égales, et j'en colorie 3. Voilà trois quarts. Bravo !"); L.short_fin()
    defi("Troisième défi : colorie cinq huitièmes.", 8, 5, "5_8", "8 parts égales, et j'en colorie 5. Voilà cinq huitièmes. Bravo !")
    defi("Quatrième défi. Attention, c'est un piège ! Colorie un demi, avec 4 parts.", 4, 2, "1_2", "Un demi, c'est la moitié. La moitié de 4 parts, c'est 2 parts. Bravo !")
    L.dit("Deux quarts, c'est égal à un demi !", img(I("disc_2_4", "disc_1_2")), sil=1.4)
    defi("Dernier défi : colorie quatre quarts.", 4, 4, "4_4", "Je colorie tout ! Quatre quarts, c'est la galette entière. Bravo !")
    L.dit(BRAVO, titre("Bravo !", *I("gribi_content"))); return L
def g3028():
    L = Lecon("G", "Le grand quiz de Gribi : fractions, comparaison, nombres décimaux, addition et monnaie.\nTon enfant a le temps de réfléchir, puis Gribi explique.", ["quiz", "fractions", "nombres décimaux", "maths CM1", "maths CM2"])
    L.dit("Bonjour les amis ! C'est l'heure du grand quiz !", titre("Le grand quiz", "etoile"))
    L.dit("Il y a cinq questions. Prends ton temps pour réfléchir. C'est parti !"); L.short_debut()
    quiz(L, "Question une. Quelle fraction de la galette est coloriée ?", img(I("disc_3_4")), "4 parts égales, et 3 parts coloriées. C'est trois quarts. Bravo !", grand("fr_3_4"), att=7)
    quiz(L, "Question deux. Quelle est la plus grande fraction : deux septièmes, ou cinq septièmes ?", grand("cmpq_2_7_5_7"), "Le dénominateur est le même, et 5 est plus grand que 2. C'est cinq septièmes. Bravo !", grand("cmp_2_7_5_7"), att=7); L.short_fin()
    quiz(L, "Question trois. Comment s'écrit 3 dixièmes, avec une virgule ?", grand("eqq_3_10"), "3 dixièmes, c'est 0 virgule 3. Bravo !", grand("eq_3_10"), att=7)
    quiz(L, "Question quatre. Calcule 1 virgule 4, plus 2 virgule 5.", grand("pose_14_plus_25_0"), "4 plus 5, 9. 1 plus 2, 3. Le résultat est 3 virgule 9. Bravo !", grand("pose_14_plus_25_2"), att=9)
    quiz(L, "Dernière question. Une baguette coûte 1 euro 20. Je donne 2 euros. Combien me rend-on ?", txt("je donne : 2 €", "je dois : 1,20 €", "on me rend : [o|......]"), "De 1 euro 20 à 2 euros, il manque 80 centimes. On me rend 80 centimes. Bravo !", txt("je donne : 2 €", "je dois : 1,20 €", "on me rend : [v|0,80 €]"), att=9)
    L.dit("Combien as-tu de bonnes réponses ? Bravo ! À bientôt, les amis !", titre("Bravo !", "etoile", "etoile", "etoile")); return L

# titre YouTube, puis titre du Short (None = titre du programme)
TITRES = {
    1022: ("Compte les parts de la galette, de 1 à 6 | Gribi 2-5 ans", "Compte les parts de la galette"), 1023: ("Le rond et la moitié du rond | Gribi 2-5 ans", None),
    1024: ("Trie par couleur : rouge, jaune, vert | Gribi 2-5 ans", "Trie les couleurs avec Gribi"), 1025: ("Les suites de couleurs : et après ? | Gribi 2-5 ans", "Rouge, jaune, rouge… et après ?"),
    1026: ("Compte jusqu'à 10, puis à l'envers | Gribi 2-5 ans", "Compte à rebours : la fusée décolle !"), 1027: ("Colorie la couronne des rois | Gribi 2-5 ans", None), 1028: ("Le grand quiz des P'tits : la galette des rois | Gribi 2-5 ans", "Le grand quiz des P'tits : la galette"),
    2022: ("Les doubles et les moitiés (CP-CE1) | L'école de Gribi", None), 2023: ("La table de 2 : l'apprendre facilement (CE1) | L'école de Gribi", "La table de 2 : répète avec Gribi"),
    2024: ("La table de 5 et son astuce (CE1) | L'école de Gribi", "La table de 5 : répète avec Gribi"), 2025: ("La table de 10 et l'astuce du zéro (CE1) | L'école de Gribi", "La table de 10 : répète avec Gribi"),
    2026: ("Problèmes de multiplication à la boulangerie (CE1) | L'école de Gribi", "Un problème à la boulangerie (CE1)"), 2027: ("Coloriage magique : tables de 2, 5 et 10 (CE1) | L'école de Gribi", None),
    2028: ("Quiz CE1 : doubles et tables de 2, 5 et 10 | L'école de Gribi", "Quiz CE1 : doubles et tables"),
    3022: ("Les fractions expliquées avec une galette (CM1-CM2) | Les défis de Gribi", "Numérateur ou dénominateur ? L'astuce"), 3023: ("Comparer des fractions : trois astuces (CM1-CM2) | Les défis de Gribi", "Un demi ou un quart : le piège !"),
    3024: ("Des fractions aux nombres décimaux (CM1-CM2) | Les défis de Gribi", "Un dixième = 0,1 : l'astuce"), 3025: ("Additionner et soustraire des décimaux (CM1-CM2) | Les défis de Gribi", "La virgule sous la virgule !"),
    3026: ("Problèmes d'euros et de centimes (CM1-CM2) | Les défis de Gribi", "Rendre la monnaie : l'astuce"), 3027: ("Le défi des fractions : colorie la bonne part (CM1) | Les défis de Gribi", "Défi : colorie la bonne fraction"),
    3028: ("Quiz CM1-CM2 : fractions et nombres décimaux | Les défis de Gribi", "Quiz : fractions et décimaux")}
def _t(f, n):
    def g(): L = f(); L.yt, L.yts = TITRES[n]; return L
    return g
LECONS = {n: _t(globals()["pmg"[n // 1000 - 1] + str(n)], n) for n in TITRES}
