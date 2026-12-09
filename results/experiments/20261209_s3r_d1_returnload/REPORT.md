# D1-767 · RETURNLOAD

Un aller-retour dont la phase de retour est **plus courte mais consomme davantage de volume** obtient **54,724 % à la minute** sur les 1 826 jours, contre **54,521 % pour TWIN**. Différence de **+0,203 point** avec IC 95 % par blocs mois [−0,355 ; +0,840] et 29 décisions changées. Aucun gain établi, aucun nouveau repère.

| Même support | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| M1, retour plus rapide avec plus de volume | 635 | 54,724 % |
| M5, même règle | 318 | 54,554 % |
| M1, durée seulement | 1 489 | 54,054 % |
| M1, retour sans filtre | 1 818 | 53,817 % |
| TWIN | — | 54,521 % |

Le nombre de jours où un token ferme double presque entre M5 et M1 (17,4 % vs 34,8 % des origines), sans démontrer que l'incrément vient de la résolution plutôt que des dates retenues par la règle. À la minute, TRAIN 2013–16 donne +0,381 point nominal par rapport à 2015–16 (1 441 contre 711 jours d'entraînement admissibles ; IC [−0,467 ; +1,277]). Ce test ne permet pas de prévoir hors réserve ni de conclure à 70 %. 

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/returnload_d1_767.py). Deux relectures identiques des métriques et sorties privées. Fixture : premier retour, seuil strict de volume, état ouvert et suffixe sans effet. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/returnload_d1_767.py local_returnload
```
