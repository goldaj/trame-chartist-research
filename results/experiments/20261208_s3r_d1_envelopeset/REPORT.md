# D1-453 ENVELOPESET

Comparer sommets et creux de la série fine de corps avec ceux d'une lecture lissée. Sur 1 706 fenêtres ajustables, 10,19 % des centres portent le même motif aux deux échelles, 27,76 % opposent creux et sommet, et 29,74 % portent un motif fin sans correspondant lissé. Le déphasage change 1 611 jetons (94,43 %). Le jeton apparié change 48 décisions face aux marges.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Accord et opposition fine/lente | 54,225 % | 0,247796 |
| Contrôle déphasé | 53,284 % | 0,247949 |
| Marges aux deux échelles | 53,987 % | 0,247753 |
| Deux champs fins seuls | 54,928 % | 0,247619 |
| Deux champs lissés seuls | 53,707 % | 0,247983 |
| TWIN | 54,521 % | 0,247736 |

Contre déphasé, +0,941 point, IC95 apparié blocs mois [+0,203 ; +1,634] ; contre TWIN −0,296 [−1,991 ; +1,380]. Le bon alignement bat son témoin mal aligné, mais pas TWIN ou la lecture fine. La lecture fine seule dépasse nominalement TWIN de +0,407 point ; bras secondaire sur le corpus déjà exploré, pas un gain indépendant validé. Préspécifier un test ciblé et ne pas optimiser le lissage par ce résultat.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/envelopeset_d1.py). Plis mensuels, seuil et repli TWIN conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/envelopeset_d1.py daily453/a`, répéter avec `daily453/b`.
