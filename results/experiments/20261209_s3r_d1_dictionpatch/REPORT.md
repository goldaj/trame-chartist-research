# D1-780 · DICTIONPATCH

Quand les deux dictionnaires fondés sur un ou deux signes minute se contredisent avec une marge de confiance prédéfinie, la règle ferme sur **1 825 des 1 826 jours**. Sur les signes suivants effectivement observables dans la fenêtre, le dictionnaire à deux signes obtient **49,86 %** (910/1 825), contre **12,44 %** (227/1 825) pour celui à un signe. **Ce n'est pas la prévision du bitcoin à J+1** : le sous-ensemble est sélectionné pour le désaccord et la justesse est celle d'un symbole minute à trois classes, pas une précision équilibrée.

| Même MONITOR J+1 | Fermetures | Direction équilibrée |
|---|---:|---:|
| Désaccord minute, dictionnaire 2013–14 | 1 825 | 53,749 % |
| Désaccord minute, dictionnaire 2014 seul | 1 816 | 53,817 % |
| Désaccord minute, heure de coupe seule | 1 825 | 54,334 % |
| Coupure minute au milieu de fenêtre | 1 826 | 53,758 % |
| Désaccord en cinq minutes | 0 | 54,521 % (TWIN intact) |
| TWIN | — | 54,521 % |

Le candidat perd **0,771 point** contre TWIN (IC 95 % par blocs mois [−1,837 ; +0,229], 88 décisions changées). Agrandir le dictionnaire de 365 à 730 jours ne bat pas non plus le dictionnaire plus court. Les dictionnaires sont gelés avant les 711 jours de calibration 2015–16 du décodeur de direction ; aucune règle n'est optimisée sur 2017–21.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/dictionpatch_d1_780.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dictionpatch_d1_780.py local_dictionpatch
```
