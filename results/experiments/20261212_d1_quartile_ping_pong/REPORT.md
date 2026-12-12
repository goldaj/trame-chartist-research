# J+1 : l’ordre des excursions au-delà des quartiles ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). **1 805 cibles TRAIN**, **1 826 jours MONITOR**. Pour chaque jour clos, les 12 premières clôtures posent les seuils ; sur les 12 suivantes, les deux derniers bras se distinguent seulement par l’ordre des dix clôtures internes. Les valeurs de début et fin et l’histogramme sont conservés.

| Bras sur les mêmes jours | BA | Corrections / nouvelles erreurs |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Momentum seul | 54,461 % | 5 / 6 |
| Momentum + histogramme | 54,140 % | 51 / 56 |
| Momentum + histogramme + ordre | 53,385 % | 56 / 76 |
| Même lecture, intérieur retourné | 53,131 % | 44 / 68 |

Le témoin change le premier côté sur 126 jours et le nombre d’alternances sur 287. Les deux bras d’ordre diffèrent sur 46 décisions. Le gain brut d’ordre contre le témoin est **+0,254 point** (IC par mois **−0,381 à +0,916**) ; contre TWIN, **−1,136 point** (IC **−2,410 à +0,131**). Pas de gain ni de candidat promu. Les intervalles sont exploratoires. Les vérifications de préfixe, unité et UTC passent.

Placer le [recalcul de TWIN](../20261212_valid_twin_reference_replay/check.py) au même endroit sous `twin_input.py`, puis lancer depuis les historiques avec `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Aucun prix, prévision individuelle, accès à la réserve ni ordre.
