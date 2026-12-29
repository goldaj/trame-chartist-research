# Persistance des pairs dans les désaccords inactifs J1

[Protocole](PROTOCOL.md) préenregistré à `8dd20f62d2f38ad72050510113005413fdc8aa4c`. 16/16 SHA, 8 963 fixtures dont 4 096 triplets de jours et signes propres (renversement des bits et permutation de l'identité des pairs, égalités de prix non supposées symétriques), 560 contrôles par préfixe. Deux replays identiques (~16 / 17 s, horloge seconde), SHA-256 `3df961156b124500896e2710d9962393cdb3829a191ab378c831d958c82573d1`. 408 scores +8 oracles, 344/344 BA et 8/8 oracles du parent reproduits exactement ; 64 nouvelles évaluations. Pas de nouvelle série, réserve fermée.

Les trois nouveaux bits ne lisent que les clôtures disponibles : stabilité majorité sur trois jours, stabilité des identités des pairs sur deux, propre divergence sur deux. Les bras ne peuvent supprimer aucune correction du nominal et n'ajoutent qu'un vote PEER dans le réservoir inactif. Les deux cerveaux gelés restent inchangés. Pour chaque classe, la connaissance des réponses n'entre dans le poids de classe et l'historique qu'après résolution ; pas de règle choisie sur TEST.

## BTC — 2019 (365 jours)

Nominal : 51.022 %, LAST 51.005, PEER 52.368, oracle non causal 64.151. Réservoir : 71 désaccords inactifs, 38 réparations plausibles et 33 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 51.620 | 14/12 | -0.953 | -2.271 | -3.844 | -1.336 |
| PERSIST-PEER-IDENT | 51.022 | 0/0 | 0.000 | -2.202 | -5.229 | -1.538 |
| PERSIST-OWN-DIVERGE | 51.022 | 0/0 | 0.000 | -2.202 | -5.229 | -1.538 |
| PERSIST-JOINT | 51.620 | 14/12 | -1.707 | -2.691 | -3.317 | -2.315 |
| PERSIST-MAJ-LAG7 | 51.022 | 0/0 | 0.000 | -2.202 | -5.229 | -1.538 |
| PERSIST-IDENT-LAG7 | 51.587 | 5/3 | -0.498 | -1.631 | -4.319 | -1.126 |
| PERSIST-JOINT-DELAY7 | 51.071 | 12/12 | -1.913 | -2.896 | -4.265 | -2.633 |
| PERSIST-INVERT | 51.222 | 14/13 | -2.277 | -3.008 | -4.068 | -2.900 |

## BTC — 2020–21 (731 jours)

Nominal : 58.891 %, LAST 57.362, PEER 56.740, oracle non causal 69.049. Réservoir : 132 désaccords inactifs, 59 réparations plausibles et 73 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 58.364 | 4/8 | -1.078 | -0.592 | -1.207 | -0.827 |
| PERSIST-PEER-IDENT | 58.440 | 1/4 | -0.882 | -0.386 | -1.244 | -0.668 |
| PERSIST-OWN-DIVERGE | 58.891 | 0/0 | 0.000 | 0.178 | -0.700 | -0.102 |
| PERSIST-JOINT | 58.514 | 3/6 | -0.916 | -0.453 | -1.067 | -0.641 |
| PERSIST-MAJ-LAG7 | 58.891 | 1/1 | -0.256 | 0.104 | -0.701 | -0.099 |
| PERSIST-IDENT-LAG7 | 58.591 | 14/16 | -1.502 | -0.542 | -0.713 | -0.786 |
| PERSIST-JOINT-DELAY7 | 58.514 | 3/6 | -0.916 | -0.453 | -1.067 | -0.641 |
| PERSIST-INVERT | 57.215 | 49/60 | -4.491 | -3.354 | -0.468 | -3.139 |

## ETH — 2019 (365 jours)

Nominal : 55.031 %, LAST 56.510, PEER 52.593, oracle non causal 64.995. Réservoir : 65 désaccords inactifs, 29 réparations plausibles et 36 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 53.454 | 10/15 | -3.809 | -5.781 | -1.853 | -2.857 |
| PERSIST-PEER-IDENT | 54.228 | 13/15 | -2.413 | -4.408 | -0.752 | -1.772 |
| PERSIST-OWN-DIVERGE | 53.983 | 12/15 | -2.776 | -4.575 | -1.117 | -2.060 |
| PERSIST-JOINT | 53.660 | 13/17 | -3.787 | -5.951 | -1.663 | -3.045 |
| PERSIST-MAJ-LAG7 | 53.641 | 15/19 | -2.944 | -4.883 | -1.181 | -2.351 |
| PERSIST-IDENT-LAG7 | 53.396 | 13/18 | -3.647 | -5.633 | -1.502 | -2.996 |
| PERSIST-JOINT-DELAY7 | 53.111 | 12/18 | -4.248 | -6.399 | -2.138 | -3.456 |
| PERSIST-INVERT | 54.365 | 6/8 | -3.362 | -5.189 | 0.059 | -2.874 |

## ETH — 2020–21 (731 jours)

Nominal : 56.404 %, LAST 55.271, PEER 57.646, oracle non causal 65.813. Réservoir : 110 désaccords inactifs, 55 réparations plausibles et 55 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 56.044 | 6/10 | -1.157 | -0.203 | -3.653 | -1.045 |
| PERSIST-PEER-IDENT | 56.431 | 1/1 | -0.256 | 0.160 | -3.202 | -0.308 |
| PERSIST-OWN-DIVERGE | 56.335 | 2/3 | -0.360 | 0.139 | -3.260 | -0.382 |
| PERSIST-JOINT | 55.464 | 2/10 | -1.740 | -0.946 | -4.186 | -1.611 |
| PERSIST-MAJ-LAG7 | 56.928 | 30/32 | -0.830 | 0.071 | -2.487 | -0.670 |
| PERSIST-IDENT-LAG7 | 56.072 | 6/10 | -1.114 | -0.262 | -3.487 | -1.090 |
| PERSIST-JOINT-DELAY7 | 55.519 | 4/12 | -1.684 | -0.887 | -4.095 | -1.549 |
| PERSIST-INVERT | 57.964 | 43/38 | -0.279 | 0.624 | -0.830 | -0.072 |

## XRP — 2019 (365 jours)

Nominal : 55.407 %, LAST 58.100, PEER 56.267, oracle non causal 68.982. Réservoir : 52 désaccords inactifs, 29 réparations plausibles et 23 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 55.400 | 9/8 | -2.201 | -5.905 | -3.247 | -2.664 |
| PERSIST-PEER-IDENT | 54.548 | 20/21 | -3.210 | -6.833 | -3.357 | -2.197 |
| PERSIST-OWN-DIVERGE | 56.561 | 28/21 | -1.422 | -4.422 | -0.515 | -0.048 |
| PERSIST-JOINT | 53.899 | 2/7 | -2.594 | -6.915 | -4.857 | -2.758 |
| PERSIST-MAJ-LAG7 | 55.611 | 23/20 | -2.344 | -5.727 | -1.563 | -1.082 |
| PERSIST-IDENT-LAG7 | 54.774 | 12/13 | -2.031 | -5.965 | -3.378 | -1.808 |
| PERSIST-JOINT-DELAY7 | 54.449 | 3/6 | -2.003 | -6.314 | -4.238 | -2.497 |
| PERSIST-INVERT | 56.094 | 15/11 | -1.259 | -4.960 | -2.233 | -0.299 |

## XRP — 2020–21 (731 jours)

Nominal : 57.433 %, LAST 56.684, PEER 55.998, oracle non causal 66.758. Réservoir : 111 désaccords inactifs, 48 réparations plausibles et 63 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 57.442 | 15/16 | -1.021 | -0.759 | -0.345 | -0.764 |
| PERSIST-PEER-IDENT | 57.618 | 20/20 | -1.052 | -0.730 | -0.087 | -0.769 |
| PERSIST-OWN-DIVERGE | 56.507 | 35/45 | -2.568 | -2.251 | -0.436 | -2.305 |
| PERSIST-JOINT | 57.282 | 8/10 | -1.076 | -0.799 | -0.487 | -0.937 |
| PERSIST-MAJ-LAG7 | 55.126 | 15/34 | -3.576 | -3.177 | -2.480 | -3.382 |
| PERSIST-IDENT-LAG7 | 55.545 | 19/35 | -3.292 | -2.954 | -2.107 | -3.066 |
| PERSIST-JOINT-DELAY7 | 57.282 | 8/10 | -1.076 | -0.799 | -0.487 | -0.937 |
| PERSIST-INVERT | 56.072 | 26/39 | -2.842 | -2.641 | -1.183 | -2.665 |

## LTC — 2019 (365 jours)

Nominal : 54.407 %, LAST 53.709, PEER 54.332, oracle non causal 64.835. Réservoir : 40 désaccords inactifs, 20 réparations plausibles et 20 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 54.077 | 17/18 | -2.518 | -3.446 | -1.026 | -0.833 |
| PERSIST-PEER-IDENT | 54.610 | 19/18 | -2.248 | -3.014 | -0.552 | -0.255 |
| PERSIST-OWN-DIVERGE | 53.806 | 14/16 | -3.022 | -3.787 | -1.750 | -1.445 |
| PERSIST-JOINT | 52.988 | 8/13 | -4.116 | -4.751 | -3.279 | -2.224 |
| PERSIST-MAJ-LAG7 | 55.713 | 20/15 | -0.602 | -1.741 | 0.549 | 1.187 |
| PERSIST-IDENT-LAG7 | 54.069 | 15/16 | -2.312 | -3.259 | -1.138 | -0.533 |
| PERSIST-JOINT-DELAY7 | 53.266 | 9/13 | -3.842 | -4.588 | -3.010 | -1.944 |
| PERSIST-INVERT | 54.685 | 1/0 | 0.000 | -1.730 | -1.623 | 0.938 |

## LTC — 2020–21 (731 jours)

Nominal : 53.661 %, LAST 53.245, PEER 51.973, oracle non causal 62.253. Réservoir : 66 désaccords inactifs, 25 réparations plausibles et 41 dommages (après coup).

| Bras | BA % | R/D vs nominal | Borne vs nominal pp | vs LAST | vs PEER | vs RAW |
|---|---:|---:|---:|---:|---:|---:|
| PERSIST-PEER-MAJ | 52.322 | 14/26 | -2.789 | -3.007 | -0.727 | -2.208 |
| PERSIST-PEER-IDENT | 52.711 | 14/23 | -2.130 | -2.422 | -0.339 | -1.517 |
| PERSIST-OWN-DIVERGE | 53.001 | 16/23 | -1.977 | -2.347 | -0.040 | -1.381 |
| PERSIST-JOINT | 53.282 | 9/13 | -1.363 | -1.637 | 0.038 | -0.806 |
| PERSIST-MAJ-LAG7 | 52.285 | 20/33 | -2.819 | -3.178 | -0.342 | -2.348 |
| PERSIST-IDENT-LAG7 | 53.269 | 25/31 | -1.879 | -2.191 | 0.524 | -1.274 |
| PERSIST-JOINT-DELAY7 | 53.297 | 10/14 | -1.324 | -1.615 | 0.032 | -0.769 |
| PERSIST-INVERT | 52.680 | 12/21 | -2.030 | -2.491 | -0.459 | -1.870 |

## Verdict

Aucun des 64 nouveaux bras ne présente une borne strictement positive vs nominal. BTC 2019 MAJ et JOINT : 51,620 % vs nominal 51,022 %, 14R/12D mais bornes −0,953 et −1,707 pp ; même BA et mêmes comptes ne garantissent pas des décisions identiques. Récent BTC MAJ 58,364 et JOINT 58,514 vs 58,891, avec 4R/8D et 3R/6D ; la divergence propre n'active rien. Le retard MAJ7 a exactement la même BA nominale, mais 1R/1D, preuve que score identique n'est pas décision identique. ETH récent inverse 57,964 vs nominal56,404 (43R/38D, borne −0,279), XRP divergent 2019 56,561 (28R/21D, borne −1,422) et LTC retard 2019 55,713 (20R/15D, borne −0,602) restent isolés. Aucun transport. Ne pas retuner les fenêtres ou polarités sur ces dates. Les oracles restent de simples plafonds. Le nombre de corrections effectivement accessibles n'offre pas, ici, de contexte suffisamment discriminant pour les sélectionner. [Agrégats](metrics.json).
