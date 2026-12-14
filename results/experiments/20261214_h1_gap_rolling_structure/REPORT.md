# H+1 · Les rangs stabilisent la fréquence, mais changent la majorité des frontières

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur 8 760 puis 8 759 origines communes, sans lire les réponses :

| Quantification | Fermetures / activations 2020 | Fermetures / activations 2021 | Jaccard exact des fronts contre fixe, 2020 / 2021 |
|---|---:|---:|---:|
| Seuils TRAIN fixes | 1 581 / 7 900 (20,01 %) | 978 / 8 557 (11,43 %) | référence |
| Rang causal 24 h | 1 522 / 8 333 (18,26 %) | 1 376 / 8 383 (16,41 %) | 28,10 % / 31,91 % |
| Rang causal 168 h | 1 444 / 8 302 (17,39 %) | 1 432 / 8 387 (17,07 %) | 37,26 % / 41,02 % |

Le rang 168 h réduit la dérive annuelle de couverture de **8,58 à 0,32 point**. Pourtant, la majorité des origines qui émettent sous au moins une des règles ne partagent pas le même front. Aux fronts identiques observés, le signe coïncide ; aucun résultat n’attribue ce fait à une règle générale. Sous choc d’amplitude haut en 2021, les taux restent différents (108/1 281 en fixe, 154/1 273 en 168 h). Le rang 168 h est une variante structurellement propre, pas une simple prolongation de la grammaire fixe ni un gain de prévision. Étape suivante : ajuster les deux règles à information égale et inclure un témoin qui conserve la couverture. Aucun label, score de marché ou accès réserve.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code ; le NPZ donne seulement les horodatages).