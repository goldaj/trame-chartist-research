# VALID — Deux fenêtres concordantes freinent les bascules, sans gain robuste à H+1

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Vote causal | 56,725 % | 54,020 % |
| Routeur initial, une fenêtre cumulée | 56,379 % | 53,857 % |
| Deux demi-fenêtres chronologiques | 56,681 % | 53,802 % |
| Témoin à observations entrelacées | 56,528 % | 53,625 % |
| Deux demi-fenêtres avec retard de 7 jours | 56,542 % | 53,654 % |

La double fenêtre réduit les décisions qui diffèrent de CUT **de 327 à 146 puis de 922 à 629**. Elle donne +0,302 [−0,047 ; +0,655] puis −0,054 [−0,435 ; +0,330] point face à la fenêtre initiale. Elle bat le témoin entrelacé et le délai sur ces deux lots, sans battre CUT ni le vote. Le Brier est pratiquement égal à CUT dans les deux cas (0,244251 vs 0,244244 puis 0,248221 vs 0,248220). Ne pas promouvoir : moins de changements n'est pas une preuve de meilleur ciblage, et les deux fenêtres ne sont pas indépendantes.

8 760 origines par année, 8 756 initialisations du parent. Test d'altération des future réponses passé pour les quatre variantes, résultats du routeur initial reproduits. Exécuter `python check.py feedback.py parent.py loader.py` depuis la racine des données gelées avec PYTHONPATH=. ; hashes des parents vérifiés par le code. Calcul CPU un fil, réserve fermée, aucun score par origine.