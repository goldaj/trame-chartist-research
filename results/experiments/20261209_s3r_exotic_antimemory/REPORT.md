# H1-739 · ANTIMEMORY — analogues historiques et figures en miroir

**Sous CUT : 55,291 % contre 55,714 % sur 43 800 origines.** Écart −0,423 point, intervalle par mois [−0,651 ; −0,207] point pour ce contraste exploratoire. 1 495 corrections et 1 678 dégradations ; Brier 0,245964 contre 0,245642. La moyenne sans miroir donne 55,260 %, la seule figure miroir opposée 55,099 %, et la demi-différence en ne retournant que les mèches 55,453 %. Le miroir complet ne bat pas le témoin direct dans l'incertitude.

La table connaît à la fois figure et miroir dans 93,52 % des fenêtres ajustables ; médianes de 7 et 6 occurrences brutes, donc le lissage par 16 pseudo-cas compte beaucoup. L'effet négatif ne démontre pas qu'aucune symétrie n'existe dans les prix ; il rejette l'intérêt directionnel du contraste exact testé. 744 origines restent à CUT. Pas d'anticipation : tranches de six heures UTC de l'origine, barres closes avant celle-ci, table calculée avant embargo.

[Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/antimemory_h1_739.py). Test du miroir involutif, du signe, des tranches et de la stabilité au futur ; deux replays exacts. Réserve fermée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/antimemory_h1_739.py exotic739/a`.
