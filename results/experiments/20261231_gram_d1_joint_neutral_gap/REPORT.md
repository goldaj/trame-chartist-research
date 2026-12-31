# GRAM · Les deux descriptions des hiatus sont peu complémentaires à support réel

[Protocole](PROTOCOL.md), gel `0dfc0b2517d12694726422992494dfb197573ae8` · [Code](run.js) · [Agrégats](metrics.json). 48/48 BA des 6 composants réels et témoins exactes ; 36 nouveaux scores (18 réels/18 nuls), 84 évaluations/rejeux. 6 561 mots synthétiques, décomposition exacte des couples (quotient/reste) et invariants du nul ; 4 050 transformations actives, codes conjoints distincts sur 2208/1956/2248 mots, contre 2208/1914/1714 pour les premiers composants seuls. 116 préfixes, deux reprises V8 identiques (4,9 et 4,8 s mur), FNV du JSON `742d88dfd0617d50`.

**BTC 2020–21 : JOINT-SIDE 57,104 %** vs GAP-SIDE 52,808 % (borne +1,543 pp), LONG-GAP-BALANCE 56,203 % (b−0,863), LAST 57,362 % (b−4,300) et COUNT8 52,992 % (b−0,011). Contre nul apparié 54,628 % borne +0,239. 121R/117D vs LAST : classe0 41/72, classe1 80/45. Libre rétrospectif 60,279 %, **480/731 (65,66 %) double support** et plafond contraint 58,042 %. Le parent LONG-GAP-BALANCE seul a 731/731 double support et plafond 58,719 %. La conjonction augmente la séparation libre mais ne crée pas une capacité disponible suffisante. En 2019, JOINT-SIDE 52,153 %, borne −4,075 LAST ; nul 55,343 %, seules bornes conjointes positives LAST et COUNT du lot. 

JOINT-ORIENT récent 54,123 % versus GAP-IMPULSE 49,799 % (b+1,975), LONG-SIGN 54,006 % (b−2,772). Double 680/731, plafond 59,115 %, libre 59,893 %. Le nul a un plafond double identique. JOINT-PERSIST 53,197 % vs LONG-TRANS 57,000 %, b−6,718. **0/18** réelles à borne positive contre les deux composants, 1/18 vs nul ; 5/36 b positives LAST,2/36 COUNT,1/36 conjointes (nul seul). Aucun alias LAST ni BA≥60. Six réels ont un plafond libre≥60, aucun sous double support. Seul plafond double≥60 : JOINT-SIDE-FIXED 2016, 61,300 % (BA réelle 51,813 %). Pas de promotion. Réserve fermée.

| Fenêtre | Code | BA % | Borne LAST pp | Borne COUNT pp | Borne GAP pp | Borne LONG pp | Borne nul pp | R/D vs LAST | Double | Plafond double % | Plafond libre % |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|
| 2015 | JOINT-ORIENT | 50.526 | 1.333 | -10.954 | -0.540 | -5.960 | -2.252 | 99/74 | 330/365 | 58.683 | 59.597 |
| 2015 | JOINT-ORIENT-FIXED | 49.074 | -0.708 | -11.477 | -5.073 | -4.776 | 0.000 | 85/69 | 336/365 | 57.038 | 59.248 |
| 2015 | JOINT-PERSIST | 45.387 | -2.944 | -15.606 | -4.306 | -6.071 | -4.757 | 43/39 | 279/365 | 55.578 | 56.855 |
| 2015 | JOINT-PERSIST-FIXED | 47.181 | -2.671 | -12.547 | -2.619 | -5.212 | 0.000 | 76/66 | 328/365 | 55.943 | 58.502 |
| 2015 | JOINT-SIDE | 50.008 | 1.987 | -11.182 | -1.011 | -3.692 | -2.404 | 64/43 | 215/365 | 54.497 | 60.478 |
| 2015 | JOINT-SIDE-FIXED | 49.409 | 1.754 | -11.974 | -2.668 | -5.328 | 0.000 | 77/58 | 231/365 | 54.646 | 60.362 |
| 2016 | JOINT-ORIENT | 47.674 | -3.552 | -12.975 | -1.936 | -7.628 | -5.260 | 55/55 | 288/366 | 54.332 | 56.859 |
| 2016 | JOINT-ORIENT-FIXED | 49.936 | -0.881 | -9.690 | -1.343 | -4.076 | 0.000 | 59/63 | 298/366 | 57.601 | 59.496 |
| 2016 | JOINT-PERSIST | 50.842 | -2.348 | -8.982 | -1.201 | -4.392 | -4.514 | 93/88 | 318/366 | 54.744 | 57.747 |
| 2016 | JOINT-PERSIST-FIXED | 51.108 | -0.567 | -9.002 | -1.880 | -3.540 | 0.000 | 86/83 | 320/366 | 55.989 | 58.104 |
| 2016 | JOINT-SIDE | 48.919 | -4.103 | -12.063 | -6.337 | -6.563 | -5.986 | 67/68 | 270/366 | 58.040 | 61.081 |
| 2016 | JOINT-SIDE-FIXED | 51.813 | 0.254 | -7.940 | -3.138 | -2.074 | 0.000 | 68/61 | 295/366 | 61.300 | 63.626 |
| 2017 | JOINT-ORIENT | 50.176 | -7.287 | -4.610 | 0.502 | -8.918 | -4.714 | 93/114 | 346/365 | 56.195 | 56.318 |
| 2017 | JOINT-ORIENT-FIXED | 49.024 | -8.854 | -5.484 | -5.027 | -10.148 | 0.000 | 82/108 | 333/365 | 57.593 | 58.054 |
| 2017 | JOINT-PERSIST | 48.610 | -10.704 | -6.651 | -2.022 | -4.468 | -3.757 | 94/119 | 284/365 | 55.493 | 57.043 |
| 2017 | JOINT-PERSIST-FIXED | 49.530 | -9.948 | -5.516 | -3.261 | -4.614 | 0.000 | 80/108 | 316/365 | 55.384 | 56.827 |
| 2017 | JOINT-SIDE | 49.071 | -8.698 | -5.705 | -9.817 | -2.723 | -7.349 | 64/87 | 213/365 | 58.026 | 62.326 |
| 2017 | JOINT-SIDE-FIXED | 53.371 | -4.704 | -1.053 | -5.372 | 1.633 | 0.000 | 82/91 | 250/365 | 56.167 | 59.822 |
| 2018 | JOINT-ORIENT | 48.728 | -11.472 | -6.968 | -9.466 | -7.701 | -5.711 | 81/105 | 308/365 | 57.497 | 59.326 |
| 2018 | JOINT-ORIENT-FIXED | 51.194 | -8.891 | -4.092 | -7.373 | -4.649 | 0.000 | 71/87 | 310/365 | 56.590 | 59.515 |
| 2018 | JOINT-PERSIST | 46.804 | -13.124 | -9.288 | 1.231 | -7.375 | -7.628 | 87/118 | 337/365 | 55.964 | 58.062 |
| 2018 | JOINT-PERSIST-FIXED | 49.096 | -11.914 | -7.594 | -0.228 | -6.145 | 0.000 | 65/89 | 300/365 | 57.169 | 59.257 |
| 2018 | JOINT-SIDE | 49.718 | -9.422 | -4.722 | -5.226 | 0.531 | -4.202 | 52/74 | 246/365 | 56.648 | 62.262 |
| 2018 | JOINT-SIDE-FIXED | 50.171 | -10.875 | -5.896 | -6.577 | -1.342 | 0.000 | 64/84 | 247/365 | 58.393 | 61.756 |
| 2019 | JOINT-ORIENT | 52.201 | -2.636 | -1.628 | -1.526 | 0.090 | -5.241 | 79/68 | 318/365 | 57.403 | 58.467 |
| 2019 | JOINT-ORIENT-FIXED | 52.901 | -2.260 | -0.639 | -1.888 | -0.825 | 0.000 | 91/76 | 314/365 | 56.840 | 58.203 |
| 2019 | JOINT-PERSIST | 54.509 | -0.039 | 0.477 | -1.179 | 0.536 | -1.820 | 82/64 | 330/365 | 56.506 | 58.900 |
| 2019 | JOINT-PERSIST-FIXED | 52.418 | -3.668 | -1.309 | -5.394 | -1.802 | 0.000 | 109/97 | 338/365 | 58.120 | 59.034 |
| 2019 | JOINT-SIDE | 52.153 | -4.075 | -2.131 | -3.831 | -3.266 | -6.026 | 91/79 | 221/365 | 53.862 | 60.094 |
| 2019 | JOINT-SIDE-FIXED | 55.343 | 0.581 | 0.957 | -1.072 | 0.425 | 0.000 | 89/66 | 238/365 | 54.811 | 60.811 |
| 2020 | JOINT-ORIENT | 54.123 | -7.301 | -2.923 | 1.975 | -2.772 | -3.603 | 139/164 | 680/731 | 59.115 | 59.893 |
| 2020 | JOINT-ORIENT-FIXED | 54.218 | -7.034 | -1.892 | 0.747 | -2.524 | 0.000 | 144/162 | 679/731 | 59.115 | 60.294 |
| 2020 | JOINT-PERSIST | 53.197 | -7.927 | -3.395 | -2.083 | -6.718 | -1.589 | 119/142 | 676/731 | 58.591 | 59.749 |
| 2020 | JOINT-PERSIST-FIXED | 51.525 | -9.430 | -4.104 | -5.574 | -8.479 | 0.000 | 91/132 | 671/731 | 58.055 | 59.139 |
| 2020 | JOINT-SIDE | 57.104 | -4.300 | -0.011 | 1.543 | -0.863 | 0.239 | 121/117 | 480/731 | 58.042 | 60.279 |
| 2020 | JOINT-SIDE-FIXED | 54.628 | -7.277 | -2.302 | -1.376 | -3.780 | 0.000 | 157/169 | 509/731 | 57.932 | 59.896 |

Rejeu : `node run.js <CSV strictement borné aux lignes 1–3654>`, source épinglée et empreinte interne. Aucun prix ou vecteur de décisions publié. Le plafond est un diagnostic utilisant les classes DEV a posteriori, pas une prédiction. Le nul préserve les positions neutres et dépendances des deux composants, pas toute autocorrélation. Les bornes restent exploratoires.
