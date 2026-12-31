# GRAM · Les intervalles neutres encadrés ne fournissent pas de gain directionnel robuste

[Protocole](PROTOCOL.md), gel `291ee55cb453046412b9e084df510a6ad6d4b399` · [Code](run.js) · [Agrégats](metrics.json). 12/12 BA témoins parent reproduites exactement, 54 nouveaux scores exploratoires (18 réels +36 nuls ; 66 évaluations/rejeux au total). 6 561 mots synthétiques, invariants de signe, renversement temporel et bornes exacts ; 4 050 transformations actives du nul apparié. Les codes se distinguent du nul apparié sur 2208/1914/1714 mots (IMPULSE/PERSIST/SIDE) et de la rotation naïve sur 2280/2842/2214. 116 contrôles préfixes ; deux reprises V8 identiques (4,2 s et 4,0 s mur), FNV du JSON `c194f6af50f47a6a`. 

**Sur BTC 2020–21**, PERSIST 53,559 % (92R/117D, classes 0 33/60,1 59/57) contre LAST 57,362 %, COUNT8 52,992 %. Borne vs LAST −6,718 points, COUNT −2,605, nul apparié −2,069 ; plafond double 58,453 % malgré support 731/731. SIDE 52,808 %, 132R/146D (classe0 14/128, classe1 118/18), b −7,803 LAST, −3,228 COUNT, −0,085 nul apparié. IMPULSE 49,799 %,191R/243D ; bénéfice contre rotation non appariée (borne +0,913) disparaît contre la rotation qui préserve les positions neutres (−3,222). Son plafond double 58,977 % sur709/731 ne constitue pas un score prédictif.

**En 2018** IMPULSE 54,824 % améliore le témoin COUNT (b +0,605), mais LAST b−3,148 et nul apparié b−0,386. Classe 0 1R/57D, classe1 53R/2D ; redistribution sévère des erreurs entre classes. En 2019 le seul résultat conjoint positif est le nul SIDE-FIXED à 55,991 % (bornes +2,116 LAST/+1,694 COUNT), et non la grammaire réelle. **0/18** réelles à borne positive contre le nul apparié ; 10/54 vs LAST,3/54 vs COUNT,1/54 conjointe (placebo),0 aliases exacts LAST,0 BA ni plafond double ≥60. Les intervalles neutres contiennent une structure de position mais ses signes n'apportent pas d'information directionnelle stable ici. Pas de promotion, réserve fermée.

| Fenêtre | Code | BA % | Borne LAST pp | Borne COUNT pp | Borne nul apparié pp | Borne permutation pp | R/D vs LAST | Support double | Plafond double % |
|---|---|---:|---:|---:|---:|---:|---|---|---:|
| 2015 | GAP-IMPULSE | 48.512 | 0.146 | -13.408 | -2.753 | -5.053 | 67/51 | 335/365 | 56.505 |
| 2015 | GAP-IMPULSE-PERM | 49.262 | 1.105 | -12.154 | -2.323 | 0.000 | 64/44 | 342/365 | 58.632 |
| 2015 | GAP-IMPULSE-FIXED | 47.713 | 0.251 | -14.278 | 0.000 | -5.376 | 56/44 | 344/365 | 57.319 |
| 2015 | GAP-PERSIST | 46.852 | -2.632 | -13.298 | -4.042 | -4.252 | 70/59 | 315/365 | 55.528 |
| 2015 | GAP-PERSIST-PERM | 45.138 | -2.605 | -16.323 | -8.891 | 0.000 | 56/53 | 365/365 | 57.484 |
| 2015 | GAP-PERSIST-FIXED | 48.311 | -1.495 | -11.239 | 0.000 | -2.988 | 80/66 | 365/365 | 57.605 |
| 2015 | GAP-SIDE | 47.898 | 0.411 | -13.095 | -4.622 | -7.106 | 48/34 | 329/365 | 58.003 |
| 2015 | GAP-SIDE-PERM | 50.706 | 3.201 | -10.882 | -1.796 | 0.000 | 63/39 | 316/365 | 55.844 |
| 2015 | GAP-SIDE-FIXED | 49.542 | 2.338 | -10.699 | 0.000 | -4.021 | 64/45 | 343/365 | 57.587 |
| 2016 | GAP-IMPULSE | 48.315 | -3.204 | -11.899 | -1.463 | -0.580 | 62/60 | 330/366 | 55.275 |
| 2016 | GAP-IMPULSE-PERM | 45.403 | -5.711 | -14.791 | -5.129 | 0.000 | 39/43 | 321/366 | 55.504 |
| 2016 | GAP-IMPULSE-FIXED | 47.335 | -3.500 | -13.007 | 0.000 | -1.879 | 37/45 | 338/366 | 58.022 |
| 2016 | GAP-PERSIST | 47.253 | -3.982 | -13.182 | -7.083 | -9.237 | 46/45 | 366/366 | 57.244 |
| 2016 | GAP-PERSIST-PERM | 52.436 | 0.934 | -7.539 | -1.524 | 0.000 | 84/73 | 366/366 | 56.126 |
| 2016 | GAP-PERSIST-FIXED | 49.835 | -1.453 | -10.195 | 0.000 | -7.154 | 77/79 | 366/366 | 57.353 |
| 2016 | GAP-SIDE | 51.108 | 0.400 | -8.489 | -4.698 | -2.913 | 58/46 | 351/366 | 56.181 |
| 2016 | GAP-SIDE-PERM | 49.231 | -1.770 | -11.402 | -8.143 | 0.000 | 51/41 | 349/366 | 56.337 |
| 2016 | GAP-SIDE-FIXED | 52.390 | 0.645 | -7.757 | 0.000 | -2.249 | 73/57 | 353/366 | 58.168 |
| 2017 | GAP-IMPULSE | 47.750 | -9.707 | -7.302 | -6.505 | -6.105 | 72/97 | 356/365 | 54.351 |
| 2017 | GAP-IMPULSE-PERM | 51.129 | -6.231 | -3.306 | -3.307 | 0.000 | 58/73 | 357/365 | 53.434 |
| 2017 | GAP-IMPULSE-FIXED | 49.088 | -8.108 | -5.101 | 0.000 | -7.203 | 75/90 | 342/365 | 55.609 |
| 2017 | GAP-PERSIST | 48.902 | -10.392 | -6.185 | -1.968 | -1.727 | 87/107 | 343/365 | 55.706 |
| 2017 | GAP-PERSIST-PERM | 45.446 | -14.337 | -9.485 | -7.209 | 0.000 | 115/150 | 336/365 | 55.905 |
| 2017 | GAP-PERSIST-FIXED | 48.241 | -11.429 | -6.755 | 0.000 | -2.001 | 82/110 | 365/365 | 55.507 |
| 2017 | GAP-SIDE | 54.604 | -2.650 | 0.060 | -0.675 | 1.969 | 85/70 | 274/365 | 56.811 |
| 2017 | GAP-SIDE-PERM | 47.215 | -10.330 | -7.101 | -7.655 | 0.000 | 71/89 | 302/365 | 56.964 |
| 2017 | GAP-SIDE-FIXED | 51.312 | -6.250 | -3.005 | 0.000 | 0.383 | 70/87 | 312/365 | 55.110 |
| 2018 | GAP-IMPULSE | 54.824 | -3.148 | 0.605 | -0.386 | 0.297 | 54/59 | 337/365 | 55.974 |
| 2018 | GAP-IMPULSE-PERM | 52.194 | -6.614 | -2.544 | -2.752 | 0.000 | 66/80 | 334/365 | 55.632 |
| 2018 | GAP-IMPULSE-FIXED | 50.803 | -10.109 | -4.782 | 0.000 | -5.755 | 90/108 | 339/365 | 56.416 |
| 2018 | GAP-PERSIST | 44.158 | -16.164 | -12.140 | -8.695 | -10.820 | 93/134 | 365/365 | 57.293 |
| 2018 | GAP-PERSIST-PERM | 50.535 | -10.571 | -5.531 | -2.713 | 0.000 | 71/90 | 307/365 | 55.905 |
| 2018 | GAP-PERSIST-FIXED | 48.416 | -11.317 | -7.721 | 0.000 | -6.937 | 64/91 | 343/365 | 58.551 |
| 2018 | GAP-SIDE | 50.493 | -10.272 | -5.990 | -5.405 | -4.783 | 84/103 | 335/365 | 56.422 |
| 2018 | GAP-SIDE-PERM | 50.203 | -11.179 | -6.554 | -7.338 | 0.000 | 71/91 | 333/365 | 58.236 |
| 2018 | GAP-SIDE-FIXED | 51.578 | -8.057 | -5.043 | 0.000 | -4.721 | 80/95 | 359/365 | 57.096 |
| 2019 | GAP-IMPULSE | 50.222 | -3.240 | -4.370 | -3.436 | -6.454 | 66/63 | 325/365 | 55.774 |
| 2019 | GAP-IMPULSE-PERM | 52.018 | -2.419 | -4.657 | -3.127 | 0.000 | 71/61 | 333/365 | 57.600 |
| 2019 | GAP-IMPULSE-FIXED | 49.895 | -3.213 | -4.299 | 0.000 | -7.438 | 63/58 | 321/365 | 55.545 |
| 2019 | GAP-PERSIST | 53.812 | -0.234 | -0.705 | -1.600 | -1.226 | 72/56 | 365/365 | 57.307 |
| 2019 | GAP-PERSIST-PERM | 50.009 | -6.336 | -4.089 | -6.071 | 0.000 | 105/101 | 365/365 | 57.687 |
| 2019 | GAP-PERSIST-FIXED | 51.904 | -4.112 | -2.215 | 0.000 | -2.193 | 106/95 | 365/365 | 57.372 |
| 2019 | GAP-SIDE | 52.488 | -3.204 | -2.620 | -7.350 | -6.561 | 112/97 | 336/365 | 54.729 |
| 2019 | GAP-SIDE-PERM | 52.071 | -0.846 | -4.468 | -9.084 | 0.000 | 57/45 | 333/365 | 54.031 |
| 2019 | GAP-SIDE-FIXED | 55.991 | 2.116 | 1.694 | 0.000 | -1.615 | 77/52 | 348/365 | 56.356 |
| 2020 | GAP-IMPULSE | 49.799 | -11.675 | -6.446 | -3.222 | 0.913 | 191/243 | 709/731 | 58.977 |
| 2020 | GAP-IMPULSE-PERM | 45.899 | -16.205 | -11.159 | -7.634 | 0.000 | 204/289 | 678/731 | 58.336 |
| 2020 | GAP-IMPULSE-FIXED | 49.398 | -12.420 | -6.869 | 0.000 | -0.772 | 174/221 | 704/731 | 58.977 |
| 2020 | GAP-PERSIST | 53.559 | -6.718 | -2.605 | -2.069 | -0.871 | 92/117 | 731/731 | 58.453 |
| 2020 | GAP-PERSIST-PERM | 50.679 | -10.131 | -5.661 | -5.011 | 0.000 | 108/153 | 731/731 | 57.362 |
| 2020 | GAP-PERSIST-FIXED | 52.594 | -7.335 | -3.008 | 0.000 | -1.415 | 57/93 | 731/731 | 57.916 |
| 2020 | GAP-SIDE | 52.808 | -7.803 | -3.228 | -0.085 | -1.620 | 132/146 | 671/731 | 57.362 |
| 2020 | GAP-SIDE-PERM | 50.890 | -10.216 | -5.292 | -4.166 | 0.000 | 136/184 | 678/731 | 57.362 |
| 2020 | GAP-SIDE-FIXED | 50.308 | -11.975 | -6.432 | 0.000 | -4.953 | 181/227 | 702/731 | 57.619 |

Rejeu : `node run.js <CSV strictement borné aux lignes 1–3654>` ; vérification d'empreinte incluse. Aucune valeur brute ni prévision unitaire publiée. Les bords neutres ne participent pas ; la rotation appariée ne conserve pas toute l'autocorrélation. Les bornes sont exploratoires sur fenêtres déjà examinées.
