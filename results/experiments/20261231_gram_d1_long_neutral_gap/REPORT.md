# GRAM · Frontière du plus long hiatus clos

[Protocole](PROTOCOL.md), gel `e1ed9d3e2d11f261bcc614127fa62670a059a0e0` · [Code](run.js) · [Agrégats](metrics.json). 12/12 BA témoins parent reproduites exactement, 54 nouveaux scores exploratoires (18 réels +36 nuls ; 66 évaluations/rejeux au total). 6 561 mots synthétiques, invariants de signe, complément et bornes exacts ; 4 050 transformations actives du nul apparié. Les codes se distinguent du nul apparié sur 450/1392/946 mots (LONG-SIGN/TRANS/BALANCE) et du nul naïf sur 1100/1752/2144. 116 contrôles préfixes ; deux reprises V8 identiques (4,0 et 4,2 s mur), FNV du JSON `5a360f321b98e0ce`.

**BTC 2020–21 : LONG-TRANS 57,000 %**, LAST 57,362 %, COUNT8 52,992 %. Borne vs LAST −2,083 points, COUNT +0,749, nul apparié +0,752, nul naïf +3,142. Sur 52 décisions modifiées, toutes les 27 réparations sont en classe hausse et tous les 25 dommages en classe non-hausse. Le gain brut 2 bonnes décisions masque une légère perte de BA et une redistribution directionnelle. Double support intégral 731/731 mais plafond 57,500 %. En 2019, même règle 50,467 %, 92R/91D mais b−4,348 vs LAST et négative vs nuls ; en 2017, 48,976 %. Pas de transport.

LONG-GAP-BALANCE récent 56,203 % et plafond double 58,719 %, 145R/147D (classe0 50/87, classe1 95/60), b−5,199 LAST/−0,759 COUNT/−0,722 nul apparié. LONG-SIGN en 2017 54,736 % avec b+0,495 contre nul apparié et +2,881 contre rotation naïve, mais b−1,238 LAST et −0,931 COUNT. Ces deux seuls cas positifs contre les deux nuls sur 18 réels ne dépassent pas les deux références. 10/54 bornes positives LAST,1/54 COUNT,0 conjointes ; 0 alias exact LAST, 0 BA/plafond double ≥60. Pas de promotion ; réserve fermée.

| Fenêtre | Code | BA % | Borne LAST pp | Borne COUNT pp | Borne nul apparié pp | Borne permutation pp | R/D vs LAST | Support double | Plafond double % |
|---|---|---:|---:|---:|---:|---:|---|---|---:|
| 2015 | LONG-SIGN | 50.539 | 0.435 | -10.080 | -0.270 | -0.817 | 92/69 | 365/365 | 57.241 |
| 2015 | LONG-SIGN-PERM | 48.280 | -1.229 | -11.884 | -4.179 | 0.000 | 87/72 | 365/365 | 55.941 |
| 2015 | LONG-SIGN-FIXED | 49.692 | -0.284 | -10.822 | 0.000 | -1.425 | 93/73 | 365/365 | 56.975 |
| 2015 | LONG-TRANS | 47.229 | 0.610 | -13.945 | -3.025 | -5.277 | 47/38 | 365/365 | 55.941 |
| 2015 | LONG-TRANS-PERM | 48.733 | 1.101 | -12.204 | -3.416 | 0.000 | 59/39 | 365/365 | 56.487 |
| 2015 | LONG-TRANS-FIXED | 48.326 | 1.429 | -12.672 | 0.000 | -4.232 | 49/36 | 365/365 | 56.094 |
| 2015 | LONG-GAP-BALANCE | 51.769 | 3.043 | -9.188 | -0.916 | -0.879 | 97/70 | 311/365 | 57.937 |
| 2015 | LONG-GAP-BALANCE-PERM | 48.397 | -0.565 | -12.811 | -6.457 | 0.000 | 84/68 | 334/365 | 57.321 |
| 2015 | LONG-GAP-BALANCE-FIXED | 51.020 | 2.158 | -10.000 | 0.000 | -1.116 | 102/78 | 316/365 | 57.704 |
| 2016 | LONG-SIGN | 51.767 | 1.403 | -8.025 | -1.745 | -5.360 | 50/47 | 339/366 | 53.993 |
| 2016 | LONG-SIGN-PERM | 53.755 | 1.049 | -7.083 | -1.993 | 0.000 | 94/74 | 340/366 | 54.533 |
| 2016 | LONG-SIGN-FIXED | 52.244 | 1.731 | -7.841 | 0.000 | -4.976 | 50/45 | 339/366 | 54.469 |
| 2016 | LONG-TRANS | 48.864 | -1.603 | -12.040 | -5.533 | -3.837 | 35/39 | 339/366 | 54.817 |
| 2016 | LONG-TRANS-PERM | 49.341 | -0.908 | -10.400 | -5.197 | 0.000 | 35/37 | 340/366 | 52.875 |
| 2016 | LONG-TRANS-FIXED | 50.504 | -0.000 | -8.474 | 0.000 | -2.937 | 78/90 | 339/366 | 55.852 |
| 2016 | LONG-GAP-BALANCE | 51.145 | 0.521 | -8.484 | -2.463 | -5.843 | 75/76 | 366/366 | 56.245 |
| 2016 | LONG-GAP-BALANCE-PERM | 52.134 | -0.160 | -9.375 | -4.867 | 0.000 | 60/52 | 345/366 | 56.218 |
| 2016 | LONG-GAP-BALANCE-FIXED | 51.383 | -0.081 | -7.981 | 0.000 | -6.365 | 75/75 | 366/366 | 55.925 |
| 2017 | LONG-SIGN | 54.736 | -1.238 | -0.931 | 0.495 | 2.881 | 44/55 | 365/365 | 55.441 |
| 2017 | LONG-SIGN-PERM | 47.936 | -10.191 | -7.421 | -5.771 | 0.000 | 80/100 | 365/365 | 56.290 |
| 2017 | LONG-SIGN-FIXED | 51.269 | -6.174 | -3.699 | 0.000 | 0.685 | 95/101 | 365/365 | 55.384 |
| 2017 | LONG-TRANS | 48.976 | -10.618 | -6.092 | -6.249 | -3.349 | 116/152 | 365/365 | 55.384 |
| 2017 | LONG-TRANS-PERM | 45.673 | -12.805 | -9.253 | -6.335 | 0.000 | 105/153 | 365/365 | 56.290 |
| 2017 | LONG-TRANS-FIXED | 48.976 | -9.623 | -5.735 | 0.000 | 0.467 | 116/152 | 365/365 | 55.384 |
| 2017 | LONG-GAP-BALANCE | 48.716 | -10.265 | -5.353 | -1.667 | 0.077 | 77/109 | 318/365 | 57.239 |
| 2017 | LONG-GAP-BALANCE-PERM | 44.310 | -15.163 | -9.679 | -7.287 | 0.000 | 116/155 | 346/365 | 58.211 |
| 2017 | LONG-GAP-BALANCE-FIXED | 46.827 | -11.919 | -8.043 | 0.000 | -2.770 | 77/113 | 318/365 | 56.332 |
| 2018 | LONG-SIGN | 52.858 | -5.833 | -1.383 | -1.775 | -2.001 | 43/55 | 346/365 | 55.758 |
| 2018 | LONG-SIGN-PERM | 50.814 | -8.854 | -5.833 | -4.699 | 0.000 | 75/93 | 346/365 | 55.632 |
| 2018 | LONG-SIGN-FIXED | 51.694 | -8.536 | -3.479 | 0.000 | -3.017 | 73/88 | 346/365 | 55.758 |
| 2018 | LONG-TRANS | 51.448 | -7.993 | -3.310 | -3.666 | -4.545 | 50/64 | 346/365 | 55.758 |
| 2018 | LONG-TRANS-PERM | 52.886 | -7.032 | -3.041 | -3.484 | 0.000 | 51/60 | 346/365 | 55.783 |
| 2018 | LONG-TRANS-FIXED | 52.265 | -7.418 | -3.640 | 0.000 | -4.703 | 52/63 | 346/365 | 56.220 |
| 2018 | LONG-GAP-BALANCE | 47.367 | -11.867 | -7.317 | -3.790 | -9.620 | 58/88 | 346/365 | 56.497 |
| 2018 | LONG-GAP-BALANCE-PERM | 52.954 | -6.331 | -3.076 | 0.305 | 0.000 | 48/58 | 335/365 | 57.003 |
| 2018 | LONG-GAP-BALANCE-FIXED | 48.722 | -11.223 | -7.308 | 0.000 | -8.377 | 56/81 | 346/365 | 57.045 |
| 2019 | LONG-SIGN | 49.806 | -4.245 | -3.914 | -0.781 | -6.811 | 52/51 | 365/365 | 54.260 |
| 2019 | LONG-SIGN-PERM | 53.283 | -1.617 | -0.544 | 0.859 | 0.000 | 103/87 | 365/365 | 56.107 |
| 2019 | LONG-SIGN-FIXED | 49.291 | -4.623 | -4.646 | 0.000 | -7.575 | 53/54 | 365/365 | 55.124 |
| 2019 | LONG-TRANS | 50.467 | -4.348 | -3.490 | -4.816 | -3.796 | 92/91 | 365/365 | 56.461 |
| 2019 | LONG-TRANS-PERM | 49.727 | -7.433 | -5.239 | -7.354 | 0.000 | 91/88 | 365/365 | 57.436 |
| 2019 | LONG-TRANS-FIXED | 51.751 | -5.644 | -2.852 | 0.000 | -2.619 | 134/126 | 365/365 | 57.059 |
| 2019 | LONG-GAP-BALANCE | 51.871 | -2.307 | -2.454 | -2.824 | -4.872 | 64/53 | 336/365 | 53.832 |
| 2019 | LONG-GAP-BALANCE-PERM | 52.365 | -2.816 | -2.395 | -4.744 | 0.000 | 119/109 | 316/365 | 57.406 |
| 2019 | LONG-GAP-BALANCE-FIXED | 51.839 | -3.102 | -2.119 | 0.000 | -5.727 | 88/76 | 335/365 | 55.227 |
| 2020 | LONG-SIGN | 54.006 | -7.271 | -2.020 | -1.598 | -1.604 | 165/180 | 731/731 | 57.500 |
| 2020 | LONG-SIGN-PERM | 53.577 | -7.793 | -2.556 | -3.155 | 0.000 | 168/187 | 682/731 | 57.362 |
| 2020 | LONG-SIGN-FIXED | 54.230 | -7.296 | -2.315 | 0.000 | -2.154 | 165/179 | 731/731 | 57.500 |
| 2020 | LONG-TRANS | 57.000 | -2.083 | 0.749 | 0.752 | 3.142 | 27/25 | 731/731 | 57.500 |
| 2020 | LONG-TRANS-PERM | 49.826 | -11.981 | -6.669 | -7.896 | 0.000 | 162/205 | 682/731 | 57.362 |
| 2020 | LONG-TRANS-FIXED | 54.154 | -6.475 | -1.798 | 0.000 | 0.803 | 80/111 | 731/731 | 57.500 |
| 2020 | LONG-GAP-BALANCE | 56.203 | -5.199 | -0.759 | -0.722 | -1.487 | 145/147 | 731/731 | 58.719 |
| 2020 | LONG-GAP-BALANCE-PERM | 54.399 | -5.420 | -1.358 | -5.145 | 0.000 | 71/94 | 672/731 | 57.362 |
| 2020 | LONG-GAP-BALANCE-FIXED | 55.903 | -5.533 | -1.118 | 0.000 | -1.890 | 143/147 | 731/731 | 58.719 |

Rejouer `node run.js <CSV strictement borné aux lignes 1–3654>` ; vérification d'empreinte incluse. Aucune valeur brute ni prévision unitaire publiée. Le nul apparié conserve les positions neutres et donc la durée des hiatus, pas tout l'ordre des événements. Les bornes restent exploratoires.
