# VALID : l’accord de deux horloges J+1 ne sélectionne pas assez de corrections

Mêmes sorties chronologiques gelées qu'au [pilote multirésolution](../20261215_d1_variation_resolution_loss/REPORT.md), sans nouvel ajustement. Lorsque le signe des deux branches converge, la moyenne de leurs probabilités garde leur côté ; sinon le score reste TWIN. À chaque origine, cette règle ne consulte pas les résultats réels.

| Indicateur | 2020 (366) | 2021 (365) |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Accord des deux | 57,383 % | 55,444 % |
| Réparations / dégradations de l’accord | 12 / 10 | 11 / 12 |
| Chronologique seul, parmi les désaccords | 8 / 10 | 4 / 11 |
| Témoin seul, parmi les désaccords | 6 / 10 | 1 / 4 |

Brier de l'accord 0,24237/0,24928, contre 0,24326/0,24991. L'intervalle de BA contre TWIN contient zéro aux deux périodes. L'oracle local qui connaît les réponses donne 64,012 % et 60,605 %, contre 62,419 % et 59,522 % au menu sans la branche chronologique : seulement 6 et 4 corrections uniques. Ces plafonds ne sont ni atteints par la règle ni une validation des 60 %. La réserve reste intacte. [Protocole](PROTOCOL.md), [métriques](metrics.json). Rejouer après le contrôle de minuit avec `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-résolution/check.py> <pilote-D1-volume-phase/check.py>`.