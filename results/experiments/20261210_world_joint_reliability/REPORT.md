# WORLD · Fiabilité d'un token entier annoncé

| Horizon | Top 1 : prévus / observés | Top 20 : prévus / observés | Top 20 aux annonces : prévus / observés |
|---|---:|---:|---:|
| H+1 (6 599 fenêtres) | 142,95 / 145 | 1 670,43 / 1 550 | 3,86 / 0 sur 17 |
| J+1 (274 dates) | 5,62 / 6 | 58,34 / 64 | 3,42 / 0 sur 17 |

« Prévus » est la somme des probabilités attribuées par le produit des cinq blocs. L’apparente concordance globale du top 1 (environ 2 %) ne garantit pas une bonne calibration partout. Le top 20 horaire est trop confiant sur ce corpus (25,31 % de masse moyenne contre 23,49 % d’occurrences) et ne retrouve aucun jeton entier lors des annonces. Le top 20 quotidien est légèrement sous-confiant en moyenne, mais échoue aux annonces lui aussi. Dix-sept événements par horizon sont insuffisants pour une conclusion générale, et les dates peuvent recouper les mêmes publications. Les probabilités de blocs ont été multipliées et non modélisées conjointement ; ne pas assimiler ce contrôle à une amélioration de direction BTC ni déclencher une sélection selon ces scores.

Prévisions WORLDHOUR et WORLDTOKEN figées, deux exécutions identiques, aucun détail par origine. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/world_joint_reliability.py experiments-local/worldhour928/first/private.npz experiments-local/worldtoken839/first/private.npz`.
