# D1-812 · FAMILIARITYGATE

**Restreindre le modèle aux motifs qu’il connaît aide peu face à la Ridge, et ne bat pas TWIN.** Sur les 13 champs M1 gelés de deux grammaires, la correction est appliquée seulement si le dixième voisin TRAIN à masque identique est suffisamment proche. Le rayon est calculé dans TRAIN sans compter l’observation elle-même. La valeur de référence reste en place partout ailleurs.

| Correction | Dates admissibles sur 1 826 | Précision équilibrée |
|---|---:|---:|
| TWIN gelé | aucune correction | 54,521 % |
| Ridge sans filtre | 1 826 | 52,324 % |
| Rayon TRAIN 50e centile | 764 | 53,181 % |
| Rayon TRAIN 80e centile (principal) | 1 255 | 52,841 % |
| Rayon TRAIN 95e centile | 1 757 | 52,519 % |
| Tirage déterministe à probabilité 80 % | 1 458 | 52,613 % |

Au seuil principal, 199 décisions changent contre TWIN (81 réparations, 118 dégradations). L’écart à la Ridge est +0,517 point (IC95 % par mois [−0,312 ; +1,409]), contre TWIN −1,679 point [−3,036 ; −0,310]. Brier 0,247894 contre TWIN 0,247736. Le seuil 50 améliore légèrement le Brier mais pas la précision directionnelle ; il n’était pas le seuil principal. Le hasard à 80 % et le rayon calibré sur TRAIN ne donnent pas la même couverture de MONITOR (79,8 % et 68,7 %), donc la comparaison ne prouve pas une supériorité du voisinage à couverture égale. Le décalage d’époque est important : les deux mots sont clos ensemble dans 485 des 1 441 dates TRAIN et 1 507 des 1 826 dates d’évaluation. Aucun groupe ne manque du minimum fixé pour apprendre son rayon.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/familiaritygate_d1_812.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; vérification d’exclusion de soi et de la distance. Pas de nouvelle grammaire ; réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/familiaritygate_d1_812.py /tmp/trame-familiaritygate
```
