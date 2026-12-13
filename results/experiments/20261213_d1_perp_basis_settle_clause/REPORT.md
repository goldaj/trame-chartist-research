# D1 · Le différentiel mark/index confirme-t-il une bascule ?

Sur **175 mêmes jours de juillet à décembre 2021**, confirmer le nouveau signe du différentiel mark/index pendant trois clôtures horaires donne **55,474 %**, sous TWIN **55,958 %**. Le modèle répare 16 décisions et en dégrade 17. Écart −0,483 point, IC mensuel **[−4,255 ; +3,459]** : aucun gain établi.

| Bras, repli inclus | Fermetures TRAIN / test | Direction équilibrée |
|---|---:|---:|
| TWIN | — | 55,958 % |
| Marque/indice, confirmation à 3 h | 35 / 70 | 55,474 % |
| Même frontière, durée seule | 35 / 70 | 55,376 % |
| Écart comparable ouvert 24 h plus tôt | 34 / 69 | 54,233 % |
| Même règle sur variations de l'indice seul | 153 / 172 | 56,539 % |

Le témoin indice seul fait nominalement mieux avec une couverture différente ; aucune attribution directe à la seule nature du champ. L’ablation durée mesure le contenu à frontière identique, écart **+0,098 point** avec IC recouvrant zéro. Brier du candidat 0,250220 vs 0,251546 TWIN, non preuve directionnelle. Même cible BTC/USD Bitstamp, avec signal Binance dérivé libellé USDT ; il ne s'agit pas d'une cotation exécutable ni d'un spread entre devises. Garde d’une heure explicite, réception historique non observée.

Deux replays identiques et préflight UTC, aucun prix ou résultat par date publié, réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Rejouer depuis le checkout historique avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar python <chemin-vers-replay.py>`.
