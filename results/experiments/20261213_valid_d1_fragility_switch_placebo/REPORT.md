# VALID · Fragilité J+1 : avantage surtout en 2019

[Protocole](PROTOCOL.md) gelé avant exécution. Le [bras original](../20261213_d1_remove_hour_fragility/REPORT.md) retourne 37 décisions en 14 strates parmi 456 journées éligibles, sur les mêmes 1 096 journées. Vrai delta **+0,427 point** face à TWIN. Parmi 5 000 affectations au hasard de même nombre de changements, année, vote initial, marge TRAIN et support, le delta médian est **−0,490 point** (quantiles 5/95 : −1,224 / +0,243) ; 3,88 % font au moins aussi bien que le bras original.

| Année de clôture | Corrections | Nouvelles erreurs |
|---|---:|---:|
| 2019 | 8 | 2 |
| 2020 | 5 | 7 |
| 2021 | 8 | 7 |

Le faible avantage est concentré en 2019 et n'est pas stable sur les trois années. Le placebo est un contrôle des changements de décision, pas une preuve : choix du candidat après exploration, tirages intrannuels non bloqués, IC original contre TWIN incluant zéro. Le support actif n'empêche pas arithmétiquement 60 % (oracle qui répare toutes les erreurs sur ce seul support : 73,647 %), sans dire qu'elles sont reconnaissables. Prochain pas seulement avec règle gelée, cohorte non réutilisée et test adapté à la dépendance temporelle. Aucun accès à la réserve ni ordres ; `OPENBLAS_NUM_THREADS=1 python run.py` depuis une copie configurée avec les sources épinglées.
