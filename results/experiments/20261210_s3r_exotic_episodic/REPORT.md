# H1-1022 · Rareté par épisodes

Comparer sans retouche de l’horloge le retour de la lettre peu récente quand la rareté est mesurée par épisodes consécutifs plutôt que par nombre d’heures. Cette variante change effectivement 727 moments sur 6 659 coupes appariées, mais la prédiction est évaluée sur les 43 800 origines dans tous les bras.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Épisodes | 7 445 | 55,657 % | 55,573 % |
| Heures (H1-1020 reproduit) | 12 218 | 55,679 % | 55,588 % |
| Épisodes, masque commun | 6 659 | 55,670 % | 55,584 % |
| Heures, masque commun | 6 659 | 55,666 % | 55,587 % |
| Durée sur la coupe épisodes | 7 445 | 55,675 % | 55,573 % |
| Marginales | 0 | 55,686 % | 55,573 % |

Écart épisodes–CUT : −0,057 point (IC95 % par mois [−0,147 ; +0,029]). Le changement de frontières est réel, mais à masque identique l’avantage long est de seulement +0,005 point et s’inverse au TRAIN court. L’essai n’ajoute pas de grammaire canonique. Deux rejeux identiques, aucun cours ou résultat par observation, réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/episodic_h1_1022.py /tmp/trame-h1-1022`.
