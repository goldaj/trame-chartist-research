# H1-863 · UNSEENQUARTERS

Les corps de plusieurs bougies peuvent ensemble couvrir le centre de quatre quarts alors que les clôtures laissent deux quarts vides. En M1, ce mot ferme dans **406 des 43 800 origines** (0,93 %). Il donne **55,712 % contre CUT 55,714 %** (−0,003 point, IC 95 % par blocs mois [−0,019 ; +0,013], 13 choix modifiés). Pas de progrès établi.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Corps + quarts sans clôture, M1 | 406 | 55,712 % |
| Mèches + quarts sans clôture, M1 | 793 | 55,717 % |
| Corps sans exiger de quarts vides, M1 | 4 771 | 55,684 % |
| Corps + quarts sans clôture, M5 | 1 506 | 55,716 % |
| CUT | — | 55,714 % |

Cette fois, agréger à cinq minutes **augmente** les occasions d'émettre : le corps agrégé trace une corde plus longue et seules six clôtures sont observées. On ne peut pas attribuer cette fréquence à une géométrie intrinsèque de la minute, ni assimiler la corde au parcours intrabougie ou aux exécutions. À M1, 2 107 fermetures TRAIN long contre 1 048 en TRAIN court, pour des scores presque identiques ; taux de fermeture très différent entre TRAIN et MONITOR.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/unseenquarters_h1_863.py). Deux sorties identiques (agrégats et prédictions privées). La correction du nom descriptif du masque n'a modifié aucun résultat. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/unseenquarters_h1_863.py local_unseenquarters
```
