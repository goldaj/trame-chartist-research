# H+1 — Le mot de retour des deux côtés ne transfère pas de signal directionnel

TRAIN 8 781 heures 2016, MONITOR 8 757 heures 2021 appariées à CUT. Le mot exige un retour de chaque côté de la plage de l'heure précédente. Le contrôle par mots de même histogramme distingue bien les retours des deux côtés des deux retours par le même côté.

| Bras | Tokens non nuls en 2021 | Précision équilibrée |
|---|---:|---:|
| CUT local | — | **53,814 %** |
| Deux retours de côtés opposés | 136 | 50,060 % |
| Deux retours, sans imposer le côté | 1 155 | 50,243 % |
| Premier retour | 4 084 | 50,910 % |
| Occupation hors plage | 6 314 | 51,079 % |

La règle stricte produit peu de mots (185 en TRAIN). La tête autonome prend toutefois une décision même pour le token nul, d'où les **4 478 décisions qui changent par rapport à CUT** (2 044 réparations et 2 434 dommages). Il ne faut pas attribuer ces changements au mot rare. IC95 descriptif de différence contre CUT [−4,839 ; −2,774] points. Rien ne motive le remplacement de CUT ni une retouche de cette règle au même horizon. Aucun prix ou résultat par origine publié ; réserve fermée.

Gel `f7233c93b2bc8ab5546b772b829e44b249e46ea3`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz CUT_GELÉ.npz` (NumPy, scikit-learn).
