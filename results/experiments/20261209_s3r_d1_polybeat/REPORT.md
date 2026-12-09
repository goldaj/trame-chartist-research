# D1-771 · POLYBEAT

La coupe inspirée de la musique se ferme quand le rythme 3 min alterne et que le dernier mouvement s'oppose à une suite stable de trois mouvements à 5 min. **53,360 %** sur les 1 826 jours, contre **54,521 % pour TWIN** (−1,161 point, IC 95 % par blocs mois [−2,244 ; −0,038], 79 changements de choix). Pas de progrès vers 70 %.

| Même MONITOR | Fermetures | Délai moyen dans la journée | Direction équilibrée, TRAIN long |
|---|---:|---:|---:|
| 3 / 5 min, observer chacun des temps | 1 823 | 191 min | 53,360 % |
| 3 / 5 min, observer seulement leurs temps communs | 1 231 | 604 min | 54,097 % |
| 3 / 6 min, horloges imbriquées | 1 820 | 213 min | 53,528 % |
| 3 / 5 min, sans exiger d’opposition | 1 826 | 90 min | 53,640 % |
| TWIN | — | — | 54,521 % |

Le changement de grille modifie beaucoup l'instant et la fréquence du token. Il ne prouve pas qu'une grille en soi soit meilleure. Étendre l'entraînement de 711 à 1 441 jours améliore le candidat nominalement de 0,322 point, insuffisant contre TWIN. La version sans opposition à TRAIN court atteint 54,691 % nominal, ce n'est pas le test primaire ni un nouveau repère.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/polybeat_d1_771.py). Deux relectures identiques, métriques et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/polybeat_d1_771.py local_polybeat
```
