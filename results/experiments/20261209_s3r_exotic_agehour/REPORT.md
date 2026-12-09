# H1-861 · AGEHOUR

**Remonter à 2012 n'apporte ici presque aucune bougie minute négociée.** Sur 8 779 heures ayant des horodatages exacts et un label, la médiane est **1 minute à volume positif par heure** et seulement **12 heures** comptent au moins 30 minutes à volume positif. Une ligne présente dans un CSV ne garantit pas une minute de transactions.

| Même MONITOR 2017–21 (43 800 origines) | TRAIN 2013–16 | Ajout 2012 complet | Ajout 2012 actif | Remplacement à taille égale |
|---|---:|---:|---:|---:|
| RECORDRELAY | 55,713 % | 55,713 % | 55,713 % | 55,713 % |
| DOUBLEMANDATE | 55,639 % | 55,711 % | 55,639 % | 55,639 % |
| CUT | 55,714 % | 55,714 % | 55,714 % | 55,714 % |

Pour RECORDRELAY, 2012 complet ajoute **2** fermetures à 4 810, aucune avec le filtre d’activité. Le contrôle à taille égale ne remplace donc aucune fermeture dans cette grammaire. Pour DOUBLEMANDATE, l’ajout sans filtre produit 518 fermetures, mais seulement deux avec le filtre ; enlever cette contrainte peut changer le modèle sans établir que le changement vient d'une bougie informative. Sur les ajouts actifs, le primaire a les mêmes décisions et les différences J+1 ne sont pas couvertes par ce test H+1. Aucun gain établi.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/agehour_h1_861.py). Deux sorties identiques (agrégats et prédictions privées). Toujours vérifier l’activité et la fraîcheur sur les archives anciennes d’une autre place ; ne pas déduire que toutes les données 2012 de toute place seraient peu informatives. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/agehour_h1_861.py local_agehour
```
