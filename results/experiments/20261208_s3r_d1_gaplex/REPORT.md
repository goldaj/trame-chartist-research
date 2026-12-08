# D1-447 GAPLEX

Les écarts au raccord entre deux bougies passent le seuil dans 1,22 % des jonctions, soit au moins une fois sur 181/1 706 fenêtres. Les corps le dépassent dans 63,94 % des positions : le témoin corps contrôle le type et non la fréquence. En revanche le déphasage des écarts et de leurs seuils conserve exactement cette fréquence et change 140 fenêtres. L'ajout change seulement quatre décisions face aux marges.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Écarts entre bougies | 52,995 % | 0,247979 |
| Écarts déphasés | 52,885 % | 0,247989 |
| Corps | 54,003 % | 0,247848 |
| Marges seules | 52,868 % | 0,247958 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, écart −1,526 point, IC95 apparié par mois [−3,093 ; −0,142]. Écarts−marges +0,127 [−0,051 ; +0,358]. Un écart enregistré n'est pas une preuve d'interruption : aucun gain prédictif établi et très peu de bascules.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/gaplex_d1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli TWIN conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gaplex_d1.py daily447/a`, répéter avec `daily447/b`.
