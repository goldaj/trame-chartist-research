# J+1 — Les erreurs récentes dans le même sens ne disent pas quand basculer

| Précision directionnelle équilibrée | 2018–19 (730 j) | 2020–21 (731 j) |
|---|---:|---:|
| TWIN | 51,32 % | **56,32 %** |
| Trois erreurs/réussites récentes, sans tenir compte du sens | **52,83 %** | 55,02 % |
| Trois dernières du même sens, avec sept jours de retard supplémentaire | 51,32 % | 54,71 % |
| Trois dernières du même sens, garde minimale | 48,56 % | 54,74 % |
| Correction globale sans chaîne | 50,70 % | 53,21 % |

Le dernier bras sélectif est sous TWIN de **2,76 et 1,58 points** (IC 95 % [−6,27 ; +0,82] et [−3,54 ; +0,44]). Ses changements font 84 corrections et 104 dégâts, puis 42 et 52. La chaîne simple sans filtrer le sens finit au-dessus du bras de même sens dans les deux lots, mais son petit avantage sur TWIN en 2018–19 ne se répète pas. La perte logarithmique n’est pas évaluée ; le Brier du bras de même sens ne progresse que dans le deuxième lot, et ne bat pas le témoin sans sens.

La chaîne principale est définie sur 724/730 et 730/731 origines, avec repli TWIN ailleurs. Vérification UTC réussie, inverser toutes les réponses après la coupure ne change pas les premiers tokens, aucune réserve lue. Rejouer depuis la racine des données TRAME avec la base épinglée, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
