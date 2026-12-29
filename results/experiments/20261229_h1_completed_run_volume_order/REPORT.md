# H+1 : transfert de l'ordre de volume dans le dernier run terminé

Protocole avant score ; 16 SHA, 4178 fixtures, 364 contrôles de préfixe, 4 215 TRAIN et 4 416 inutilisés, deux fenêtres de 1 335 TEST. Deux replays bit-identiques (résultat SHA-256 `5b6406612de1f32fd40bb02911701700b65e6fbfd7a897ca579d70a44136a7a2`). 18 scores + 2 plafonds de masque. Le run terminé existe à 1 334 et 1 335 origines ; l'oracle qui corrige chaque erreur dans ce masque arrive à 100 % dans les deux fenêtres (l'unique origine sans run est correctement classée par LAST). **Ce résultat est tautologique à couverture presque totale, pas un plafond réaliste de sélection ni une preuve de qualité des experts.** Le témoin de rotation change l'ordre de 375 et 324 runs, longueur et sac préservés.

LAST-FULL 54,482/56,341 % vs LAST 54,954/57,019 %, 54R60D/44R53D, bornes −1,728/−1,693 pp. Les comparaisons avec ROT et LEN-BAG ne séparent pas le modèle d'ordre (bornes ≤0). LAST-LEN/BAG/ORDER changent une unique décision dans la première fenêtre et aucune dans la deuxième, tandis que FULL en modifie 113/97 dans le masque ; aucun gain. COUNT quatre réparations zéro dommage puis 1/1, signal déjà observé, non transporté. Rien à promouvoir.

| Fenêtre | Bras | BA % | Δ LAST pp | Borne LAST pp | R/D | Borne LEN-BAG | Borne ROT | Borne LAG |
|---|---|---:|---:|---:|---|---:|---:|---:|
| 2019AugSep | LAST | 54.954 | 0.000 | 0.000 | 0/0 | -0.699 | -0.442 | -1.148 |
| 2019AugSep | COUNT | 55.268 | 0.314 | 0.078 | 4/0 | -0.477 | -0.158 | -0.774 |
| 2019AugSep | LAST-LEN | 54.882 | -0.072 | -0.213 | 0/1 | -0.765 | -0.522 | -1.230 |
| 2019AugSep | LAST-BAG | 54.882 | -0.072 | -0.213 | 0/1 | -0.765 | -0.522 | -1.230 |
| 2019AugSep | LAST-ORDER | 54.882 | -0.072 | -0.213 | 0/1 | -0.765 | -0.522 | -1.230 |
| 2019AugSep | LAST-LEN-BAG | 54.916 | -0.037 | -0.715 | 25/28 | 0.000 | -0.229 | -1.146 |
| 2019AugSep | LAST-FULL | 54.482 | -0.472 | -1.728 | 54/60 | -1.432 | -0.397 | -1.943 |
| 2019AugSep | LAST-FULL-ROT | 54.367 | -0.586 | -1.614 | 50/58 | -1.322 | 0.000 | -1.993 |
| 2019AugSep | LAST-FULL-LAG | 54.674 | -0.280 | -1.571 | 73/78 | -1.612 | -1.259 | 0.000 |
| 2019NovDec | LAST | 57.019 | 0.000 | 0.000 | 0/0 | 0.304 | 0.001 | 0.204 |
| 2019NovDec | COUNT | 57.022 | 0.003 | -0.149 | 1/1 | 0.270 | -0.011 | 0.223 |
| 2019NovDec | LAST-LEN | 57.019 | 0.000 | 0.000 | 0/0 | 0.304 | 0.001 | 0.204 |
| 2019NovDec | LAST-BAG | 57.019 | 0.000 | 0.000 | 0/0 | 0.304 | 0.001 | 0.204 |
| 2019NovDec | LAST-ORDER | 57.019 | 0.000 | 0.000 | 0/0 | 0.304 | 0.001 | 0.204 |
| 2019NovDec | LAST-LEN-BAG | 55.901 | -1.119 | -1.905 | 23/39 | 0.000 | -1.000 | -1.033 |
| 2019NovDec | LAST-FULL | 56.341 | -0.678 | -1.693 | 44/53 | -0.481 | -0.314 | -0.723 |
| 2019NovDec | LAST-FULL-ROT | 56.141 | -0.878 | -1.785 | 40/52 | -0.558 | 0.000 | -0.937 |
| 2019NovDec | LAST-FULL-LAG | 55.494 | -1.526 | -2.881 | 57/78 | -1.852 | -2.143 | 0.000 |

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py 2018_H1 2018_Q3 2018_Q4 2019_4MOIS` depuis archives déjà admises, SHA vérifiés. Aucun prix, prévision par cas, poids ni réserve publiée. Prochain contrôle de pondération intra-épisode si utile, avec mass-normalisation et rétrécissement uniforme à budget identique comme en J1, jamais sélection sur ces scores.
