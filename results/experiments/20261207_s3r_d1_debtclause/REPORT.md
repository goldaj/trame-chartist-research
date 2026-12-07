# D1-355 · DEBTCLAUSE : conserver le reliquat change la coupe, pas dans le bon sens

Sur 1 706 jours avec ajustement, conserver le dépassement du seuil change les frontières sur 862 jours (50,5 %). Il forme 4,60 clauses par jour en moyenne contre 3,58 après remise à zéro, et laisse un fragment ouvert dans 1 192 cas contre 1 319. La grammaire a donc bien changé, mais ne fait pas mieux en direction à J+1.

| Bras | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Marges seules | 53,190 % | 0,247824 |
| Remise à zéro | 52,597 % | 0,248220 |
| À reliquat | 52,520 % | 0,248250 |
| Mêmes frontières, résumé classique | 52,487 % | 0,248082 |

Sur 1 826 décisions, l’écart du reliquat à TWIN est de −2,000 points (IC descriptif apparié par mois [−3,755 ; −0,273]), à la remise à zéro de −0,076 point (IC [−1,468 ; +1,333]), aux mêmes frontières de +0,034 (IC [−1,381 ; +1,458]). Davantage de frontières ne compense pas la baisse ; pas de retouche des seuils sur ce lot.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/debtclause_d1.py), [agrégats](metrics.json). Deux répliques identiques octet pour octet ; collision, causalité d’un préfixe et échelle vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/debtclause_d1.py daily355/a`. Données et repère épinglés par empreinte, réserve fermée, aucune sortie par cas publiée.
