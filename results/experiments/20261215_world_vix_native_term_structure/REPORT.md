# WORLD · La pente du VIX n'apporte pas de gain directionnel robuste

| Prochaine clôture VIX | 2020 (253 séances) | 2021 (251 séances) |
|---|---:|---:|
| VIX historique seul | 53,60 % | 52,93 % |
| + rendements S&P | 54,05 % | 51,05 % |
| Niveaux 30j et 3m | 51,98 % | 57,16 % |
| Pente et contexte S&P | 53,99 % | 55,59 % |
| Pente antérieure de cinq observations | 55,28 % | 52,79 % |

Les niveaux donnent 57,16 % et améliorent le Brier en 2021, mais font moins bien que VIX seul en 2020 ; le delta 2021 de +4,23 points reste incertain (IC95 % −0,94 à +9,40). Pour la pente, les deux deltas sont compatibles avec zéro et le témoin ancien bat la pente courante en 2020. 749 origines TRAIN, 504 séances identiques entre bras, aucun remplissage. L'indice et sa direction ne constituent pas une stratégie sur un futur de volatilité.

[Protocole](PROTOCOL.md) fixé à `054b4a5c6e1fdbadf766209d88d9862d3e110416`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py SP500_CSV VIX_CSV VIX3M_CSV`. Données FRED, date d'observation strictement antérieure pour les variables, test de mutation et vieillissement passé ; pas d'horloge de réception mesurée. Réserve fermée.