# VALID · Onze décalages ne changent pas le verdict du signal ETH/BTC à H+1

Même fit 2020 et mêmes demi-années 2021 que [le pilote relatif](../20261215_h1_ethbtc_relative_sequence/REPORT.md). Les onze rotations non nulles des douze retours fermés, et l’espérance sous rotation calculée à partir des fréquences marginales (incluant les variations nulles), servent de témoins et non de candidats sélectionnés.

| Lot | CUT | Séquence réelle | Témoin marges | Oracle des douze phases |
|---|---:|---:|---:|---:|
| 2021 S1, 4 344 h | 52,643 % | 52,526 % | 52,619 % | 52,781 % |
| 2021 S2, 4 415 h | 54,962 % | 54,871 % | 54,871 % | 55,098 % |

Le vrai ordre n’a pas d’avantage contre les témoins : **11/11** puis **8/11** rotations égalent ou dépassent son score directionnel. À trois pas, le mot change sur 3 120/4 287 et 3 179/4 371 heures admissibles ; varier la phase ne change donc pas le verdict malgré les cas où le témoin était inerte. En connaissant chaque réponse et en autorisant le choix libre du meilleur expert parmi ces phases à chaque origine, **six erreurs réparables seulement par lot** : plafond inférieur à 60 % même avec ce menu. Les phases partagent les mêmes données et ne sont pas des validations indépendantes.

Rejouer au sein du corpus pré-2022 avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/h1_ethbtc_relative_sequence/check.py répertoire_BTCUSDT répertoire_ETHBTC`. Aucun prix ou cas individuel diffusé, réserve fermée.
