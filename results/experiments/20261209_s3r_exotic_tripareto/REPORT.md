# H1-855 · TRIPARETO

Chaque paire d’axes (amplitude, corps, volume) peut être dépassée par un témoin historique différent sans qu’un seul témoin dépasse les trois. Cette frontière produit **3 428 fermetures (7,8 % des 43 800 origines)** à la minute, contre 232 à 5 min (0,5 %). Même support de décision, mais ensemble des fermetures différent.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Trois paires, pas de dominateur commun, M1 | 3 428 | **55,727 %** |
| Dominateur sur trois axes permis, M1 | 43 783 | 55,698 % |
| Trois axes séparés, sans dominateur commun, M1 | 29 551 | 55,590 % |
| Trois paires sans dominateur commun, M5 | 232 | 55,711 % |
| CUT | — | 55,714 % |

Écart primaire +0,012 point, IC 95 % par blocs mois [−0,070 ; +0,089], 257 changements de décision ; aucun gain établi et objectif de 60 % non atteint. TRAIN long dispose de 657 fermetures contre 258 avec 2015–16 seulement (55,702 % nominal), sans prouver que l’écart tient spécifiquement à la taille. La comparaison M1/M5 n’isole pas les opportunités d’observation.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/tripareto_h1_855.py). Deux relectures identiques, métriques et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tripareto_h1_855.py local_tripareto
```
