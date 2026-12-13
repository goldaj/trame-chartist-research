# H+1 · À taille égale, la composition de TRAIN pèse davantage sur ce pilote

Sur **les mêmes 8 760 heures de 2021**, CUT fait **53,807 %**. En gardant **8 740 heures d’ajustement** par bras annuel, le correcteur à intervalles réels varie de **52,968 % à 53,581 %**, soit **0,614 point** selon l'année incluse. Mélanger quatre années à taille égale donne **53,145 %** ; quadrupler ce même mélange, à parts annuelles égales et régularisation constante par observation, ne donne que **53,193 %** (+0,048 point). Même en quadruplant le nombre de cas, ce correcteur répare 120 erreurs de CUT et en ajoute 175.

| TRAIN | Comptes seuls | Intervalles réels | Intervalles fixes |
|---|---:|---:|---:|
| 2017, 8 740 h | 52,905 % | 52,968 % | 52,809 % |
| 2018, 8 740 h | 53,182 % | 53,232 % | 53,072 % |
| 2019, 8 740 h | 53,626 % | 53,384 % | 53,147 % |
| 2020, 8 740 h | 53,468 % | 53,581 % | 53,548 % |
| 2017–20, 8 740 h | 53,260 % | 53,145 % | 53,014 % |
| 2017–20, 34 960 h | 53,367 % | 53,193 % | 53,252 % |

Les deux mélanges sont imbriqués, mais l’écart entre eux est **descriptif** : l'échantillon court est espacé, donc le sous-échantillonnage modifie aussi les heures retenues à l'intérieur des années. Aucune preuve que 2020 serait le meilleur choix futur ni que l'apport intrinsèque de la grammaire soit indépendant du TRAIN. Aucun des bras ne dépasse CUT et les deux mélanges à intervalles réels ont des intervalles mensuels descriptifs entièrement sous CUT. Empreintes et fixtures d'origine vérifiées, bras court d'origine reproduit avant comparaison. Aucun accès à la réserve ni promotion.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python replay.py input exotic54/private_predictions.npz`. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
