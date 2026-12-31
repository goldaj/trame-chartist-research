# J+1 — stabilité du décodeur sur deux moitiés TRAIN

Protocole [gelé](PROTOCOL.md) au commit `b8d14e5b141071ab92f3e2aef1f30326853bdebd`; exécution V8 hébergée, moteur JS autonome, deux reprises 50.488 et 50.146 s, JSON FNV64 `288180c7c968633d`. Parité exacte des 468 agrégats du parent (pas seulement BA), 116 contrôles de préfixes; 72 nouvelles politiques (0 nouvel alphabet). [Code](run.js) et [agrégats](metrics.json). Reproduction `node run.js <CSV borné>` avec le préfixe exact décrit au protocole. 540 évaluations/rejeux, pas 540 nouveaux modèles. Aucun accès réserve.

## Résultat
Sur 2020–21 JOINT-TAIL-REUSE, 681/731 origines appartiennent à une cellule suffisamment soutenue par les deux moitiés; **471/681 (69,16 %) sont en désaccord de direction entre moitiés**, alors même que la quantité d'observations paraît suffisante. Ce désaccord est mesuré sans label TEST (pondération par occurrences TEST, lecture descriptive), et peut refléter variabilité d'échantillonnage autant que non-stationnarité. HALF conserve 210, HALF-CAL seulement 29. BA parent49,391 %, HALF54,760 %, HALF-CAL56,479 %, LAST57,362 %, COUNT8 52,992 %. HALF-CAL a 5 réparations classe 0 contre 13 dommages classe 1; borne relative LAST −1,458 pp, COUNT −0,007 pp et rotation −2,437 pp. Le filtrage améliore le mauvais parent (borne +3,404 pp), pas les deux témoins. LEADS : 380/717 désaccords, 59 origines après CAL; NET-GAP351/552, 18 après CAL. En 2019 LEADS-HALF atteint51,820 % vs LAST48,995 %, borne +0,083 pp LAST mais −3,517 pp COUNT, et CAL réduit à 6 origines, retour exact LAST.

Maximum des 72 : 57,607 % (ROT-HALF-CAL, 35 origines récentes, borne −0,732 pp LAST). 25 alias LAST, 2 bornes positives LAST, 7 COUNT, **0 conjointes**, zéro BA≥60 %. Les résultats ne justifient pas de donner davantage de poids aux cellules seulement parce qu'elles sont récurrentes; la contradiction intra-TRAIN est elle-même massive. Pas de promotion, pas de réouverture de la réserve; ne pas chercher le découpage optimal des moitiés sur ces résultats.

### 2015

LAST 44.059 %, COUNT8 55.274 %, n=365.

| Politique | BA % | soutien préaccord | désaccord | joué | R/D vs LAST | borne LAST pp | borne COUNT pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOINT-LEADS-HALF | 43.078 | 53 | 13 | 40 | 5/9 | -2.323 | -18.465 |
| JOINT-LEADS-HALF-CAL | 44.059 | 53 | 13 | 0 | 0/0 | 0.000 | -17.382 |
| JOINT-LEADS-ROT-HALF | 45.471 | 25 | 4 | 21 | 5/0 | 0.581 | -15.869 |
| JOINT-LEADS-ROT-HALF-CAL | 44.059 | 25 | 4 | 9 | 0/0 | 0.000 | -17.382 |
| JOINT-TAIL-REUSE-HALF | 44.059 | 93 | 43 | 50 | 0/0 | 0.000 | -17.382 |
| JOINT-TAIL-REUSE-HALF-CAL | 44.059 | 93 | 43 | 19 | 0/0 | 0.000 | -17.382 |
| JOINT-TAIL-REUSE-ROT-HALF | 44.059 | 42 | 0 | 42 | 0/0 | 0.000 | -17.382 |
| JOINT-TAIL-REUSE-ROT-HALF-CAL | 44.059 | 42 | 0 | 36 | 0/0 | 0.000 | -17.382 |
| JOINT-NET-GAP-HALF | 43.294 | 7 | 0 | 7 | 2/5 | -2.140 | -18.326 |
| JOINT-NET-GAP-HALF-CAL | 44.059 | 7 | 0 | 0 | 0/0 | 0.000 | -17.382 |
| JOINT-NET-GAP-ROT-HALF | 44.059 | 0 | 0 | 0 | 0/0 | 0.000 | -17.382 |
| JOINT-NET-GAP-ROT-HALF-CAL | 44.059 | 0 | 0 | 0 | 0/0 | 0.000 | -17.382 |

### 2016

LAST 46.932 %, COUNT8 54.954 %, n=366.

| Politique | BA % | soutien préaccord | désaccord | joué | R/D vs LAST | borne LAST pp | borne COUNT pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOINT-LEADS-HALF | 47.317 | 152 | 31 | 121 | 7/4 | -0.851 | -12.689 |
| JOINT-LEADS-HALF-CAL | 46.932 | 152 | 31 | 32 | 0/0 | 0.000 | -13.006 |
| JOINT-LEADS-ROT-HALF | 47.701 | 172 | 111 | 61 | 18/21 | -1.684 | -13.048 |
| JOINT-LEADS-ROT-HALF-CAL | 47.738 | 172 | 111 | 27 | 4/2 | -0.169 | -12.380 |
| JOINT-TAIL-REUSE-HALF | 46.932 | 137 | 71 | 66 | 0/0 | 0.000 | -13.006 |
| JOINT-TAIL-REUSE-HALF-CAL | 46.932 | 137 | 71 | 41 | 0/0 | 0.000 | -13.006 |
| JOINT-TAIL-REUSE-ROT-HALF | 48.471 | 181 | 37 | 144 | 10/7 | -0.697 | -11.251 |
| JOINT-TAIL-REUSE-ROT-HALF-CAL | 46.932 | 181 | 37 | 27 | 0/0 | 0.000 | -13.006 |
| JOINT-NET-GAP-HALF | 44.222 | 32 | 6 | 26 | 8/18 | -4.643 | -15.199 |
| JOINT-NET-GAP-HALF-CAL | 46.932 | 32 | 6 | 0 | 0/0 | 0.000 | -13.006 |
| JOINT-NET-GAP-ROT-HALF | 47.189 | 83 | 36 | 47 | 6/7 | -1.490 | -12.935 |
| JOINT-NET-GAP-ROT-HALF-CAL | 46.932 | 83 | 36 | 9 | 0/0 | 0.000 | -13.006 |

### 2017

LAST 53.403 %, COUNT8 49.180 %, n=365.

| Politique | BA % | soutien préaccord | désaccord | joué | R/D vs LAST | borne LAST pp | borne COUNT pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOINT-LEADS-HALF | 50.763 | 262 | 178 | 84 | 12/16 | -3.997 | -3.907 |
| JOINT-LEADS-HALF-CAL | 53.403 | 262 | 178 | 0 | 0/0 | 0.000 | -1.412 |
| JOINT-LEADS-ROT-HALF | 52.728 | 250 | 104 | 146 | 37/39 | -4.334 | -3.041 |
| JOINT-LEADS-ROT-HALF-CAL | 52.421 | 250 | 104 | 25 | 6/7 | -2.238 | -2.337 |
| JOINT-TAIL-REUSE-HALF | 51.054 | 230 | 42 | 188 | 11/17 | -4.122 | -3.797 |
| JOINT-TAIL-REUSE-HALF-CAL | 53.403 | 230 | 42 | 16 | 0/0 | 0.000 | -1.412 |
| JOINT-TAIL-REUSE-ROT-HALF | 53.249 | 248 | 132 | 101 | 16/19 | -2.129 | -1.618 |
| JOINT-TAIL-REUSE-ROT-HALF-CAL | 52.819 | 248 | 132 | 62 | 1/4 | -1.389 | -1.969 |
| JOINT-NET-GAP-HALF | 53.403 | 137 | 107 | 30 | 0/0 | 0.000 | -1.412 |
| JOINT-NET-GAP-HALF-CAL | 53.403 | 137 | 107 | 0 | 0/0 | 0.000 | -1.412 |
| JOINT-NET-GAP-ROT-HALF | 53.710 | 128 | 73 | 55 | 5/6 | -1.660 | -1.460 |
| JOINT-NET-GAP-ROT-HALF-CAL | 53.710 | 128 | 73 | 17 | 5/6 | -1.660 | -1.460 |

### 2018

LAST 55.632 %, COUNT8 51.347 %, n=365.

| Politique | BA % | soutien préaccord | désaccord | joué | R/D vs LAST | borne LAST pp | borne COUNT pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOINT-LEADS-HALF | 53.802 | 304 | 124 | 180 | 36/43 | -5.562 | -1.968 |
| JOINT-LEADS-HALF-CAL | 55.279 | 304 | 124 | 23 | 7/8 | -1.765 | 0.567 |
| JOINT-LEADS-ROT-HALF | 54.819 | 305 | 174 | 131 | 39/43 | -4.090 | -0.357 |
| JOINT-LEADS-ROT-HALF-CAL | 55.199 | 305 | 174 | 75 | 24/26 | -3.302 | 0.417 |
| JOINT-TAIL-REUSE-HALF | 52.538 | 233 | 77 | 156 | 39/50 | -7.612 | -3.273 |
| JOINT-TAIL-REUSE-HALF-CAL | 56.295 | 233 | 77 | 31 | 12/10 | -1.390 | 1.637 |
| JOINT-TAIL-REUSE-ROT-HALF | 55.147 | 253 | 128 | 125 | 44/46 | -3.872 | -0.051 |
| JOINT-TAIL-REUSE-ROT-HALF-CAL | 54.588 | 253 | 128 | 10 | 3/7 | -2.381 | -0.617 |
| JOINT-NET-GAP-HALF | 52.964 | 204 | 118 | 86 | 16/26 | -5.387 | -2.209 |
| JOINT-NET-GAP-HALF-CAL | 55.632 | 204 | 118 | 0 | 0/0 | 0.000 | 0.961 |
| JOINT-NET-GAP-ROT-HALF | 54.735 | 199 | 86 | 113 | 44/48 | -6.748 | -1.119 |
| JOINT-NET-GAP-ROT-HALF-CAL | 55.632 | 199 | 86 | 6 | 0/0 | 0.000 | 0.961 |

### 2019

LAST 48.995 %, COUNT8 50.239 %, n=365.

| Politique | BA % | soutien préaccord | désaccord | joué | R/D vs LAST | borne LAST pp | borne COUNT pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOINT-LEADS-HALF | 51.820 | 323 | 137 | 186 | 40/30 | 0.083 | -3.517 |
| JOINT-LEADS-HALF-CAL | 48.995 | 323 | 137 | 6 | 0/0 | 0.000 | -7.324 |
| JOINT-LEADS-ROT-HALF | 50.207 | 347 | 124 | 223 | 44/40 | -2.071 | -5.737 |
| JOINT-LEADS-ROT-HALF-CAL | 50.059 | 347 | 124 | 137 | 23/19 | -1.798 | -6.200 |
| JOINT-TAIL-REUSE-HALF | 51.339 | 321 | 158 | 163 | 47/38 | -1.770 | -4.667 |
| JOINT-TAIL-REUSE-HALF-CAL | 48.995 | 321 | 158 | 7 | 0/0 | 0.000 | -7.324 |
| JOINT-TAIL-REUSE-ROT-HALF | 46.302 | 282 | 128 | 154 | 23/33 | -6.177 | -9.940 |
| JOINT-TAIL-REUSE-ROT-HALF-CAL | 48.313 | 282 | 128 | 17 | 7/10 | -2.265 | -7.795 |
| JOINT-NET-GAP-HALF | 49.044 | 231 | 176 | 55 | 15/15 | -1.989 | -6.474 |
| JOINT-NET-GAP-HALF-CAL | 48.995 | 231 | 176 | 21 | 0/0 | 0.000 | -7.324 |
| JOINT-NET-GAP-ROT-HALF | 49.461 | 241 | 121 | 120 | 25/23 | -1.941 | -8.174 |
| JOINT-NET-GAP-ROT-HALF-CAL | 49.727 | 241 | 121 | 29 | 7/4 | -0.659 | -7.141 |

### 2020–2021

LAST 57.362 %, COUNT8 52.992 %, n=731.

| Politique | BA % | soutien préaccord | désaccord | joué | R/D vs LAST | borne LAST pp | borne COUNT pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOINT-LEADS-HALF | 52.021 | 717 | 380 | 337 | 70/109 | -7.857 | -4.193 |
| JOINT-LEADS-HALF-CAL | 55.915 | 717 | 380 | 59 | 10/18 | -2.494 | -0.325 |
| JOINT-LEADS-ROT-HALF | 53.311 | 707 | 295 | 412 | 103/129 | -7.170 | -3.125 |
| JOINT-LEADS-ROT-HALF-CAL | 54.690 | 707 | 295 | 122 | 32/48 | -4.693 | -1.910 |
| JOINT-TAIL-REUSE-HALF | 54.760 | 681 | 471 | 210 | 39/56 | -4.513 | -1.631 |
| JOINT-TAIL-REUSE-HALF-CAL | 56.479 | 681 | 471 | 29 | 5/13 | -1.458 | -0.007 |
| JOINT-TAIL-REUSE-ROT-HALF | 50.850 | 665 | 264 | 401 | 78/123 | -9.209 | -5.546 |
| JOINT-TAIL-REUSE-ROT-HALF-CAL | 57.607 | 665 | 264 | 35 | 10/10 | -0.732 | 1.357 |
| JOINT-NET-GAP-HALF | 53.081 | 552 | 351 | 201 | 41/70 | -6.905 | -2.948 |
| JOINT-NET-GAP-HALF-CAL | 56.204 | 552 | 351 | 18 | 4/14 | -2.069 | -0.118 |
| JOINT-NET-GAP-ROT-HALF | 49.398 | 535 | 205 | 330 | 57/112 | -11.086 | -7.224 |
| JOINT-NET-GAP-ROT-HALF-CAL | 57.362 | 535 | 205 | 11 | 0/0 | 0.000 | 1.056 |
