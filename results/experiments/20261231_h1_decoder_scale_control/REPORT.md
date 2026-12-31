# H+1 · Contrôle d'échelle du décodeur

[Protocole](PROTOCOL.md) préenregistré à `a92ab8b70548478dfcfdae4daa090dff1bb79b6b`; [code](check.py), [agrégats](metrics.json). 22/22 résultats parent exactement reproduits, 10 évaluations supplémentaires (5 bras ×2 fenêtres). 16 SHA, 225 géométries, 25 permutations bijectives, 364 préfixes; deux exécutions 1,690 et 1,582 s, mêmes octets SHA256 `674114345123663f980a62e9117b6cd7950f3890c3fc10d5e61b71d81fc3d483`.

| Bras | Août–sept BA % | Nov–déc BA % | Nov–déc Brier équilibré | Borne ΔLAST nov–déc (pp) |
|---|---:|---:|---:|---:|
| LAST | 54.954 | 57.019 | — | — |
| COUNT8 | 55.268 | 57.022 | — | — |
| SIGNED | 54.954 | 57.019 | — | 0.000 |
| ABS | 54.954 | 57.019 | — | 0.000 |
| JOINT | 54.549 | 55.023 | — | -3.638 |
| PERM-JOINT | 54.549 | 55.023 | — | -3.638 |
| LINEAR-LAST | 54.954 | 57.019 | 0.245188 | 0.000 |
| RAW4 | 55.168 | 56.404 | 0.243748 | -2.048 |
| CROSS4 | 55.311 | 56.890 | 0.243804 | -1.364 |
| SCALAR | 54.954 | 57.019 | 0.245188 | 0.000 |
| PERM-SCALAR | 54.954 | 57.019 | 0.245247 | 0.000 |
| RAW-SMALL | 54.954 | 57.019 | 0.245187 | 0.000 |
| FLOOR | 55.168 | 56.404 | 0.243748 | -2.048 |
| FLOOR-SMALL | 54.954 | 57.019 | 0.245187 | 0.000 |
| STD | 55.168 | 56.404 | 0.243714 | -2.048 |
| STD-SMALL | 55.168 | 56.404 | 0.243714 | -2.048 |

Même information multipliée par .01 : les quatre petits bras (2 types ×2 fenêtres) deviennent exactement LAST. Sur la récente, RAW 56,404→57,019 %, 84 corrections et 76 dégradations, borne −0,956pp vs RAW, mais aucune décision nouvelle vs LAST. En août–septembre, 55,168→54,954 %, borne −1,527pp. STD et STD-SMALL donnent les mêmes probabilités à 1e-10 et mêmes décisions ; les deux gardent précisément les décisions RAW sur les deux fenêtres, recent Brier .243714 vs RAW .243748. L'effet d'unité non normalisé n'est pas nouvelle information. Aucune des 10 bornes positives vs LAST ni COUNT, aucun score ≥60. Préconisation de contrôle : invariant d'unité avec normalisation TRAIN avant comparaison du décodeur, et témoin de repli explicite. Pas de promotion ni réserve ouverte.
