# D1-751 · BRACKETMATCH

**L'avantage apparent du raccord sur la contradiction simple disparaît presque à couverture égale.** [D1-750](../20261209_s3r_d1_bracketpardon/REPORT.md) comparait le raccord minute (158 fermetures) à une contradiction brute (1 316 fermetures). Ici, toutes les variantes ne peuvent modifier TWIN que sur les **mêmes 158 jours** de MONITOR, et elles apprennent sur les **mêmes 81 ou 163 exemples** TRAIN, selon la profondeur. Sur chaque jour sélectionné, la contradiction simple était déjà connue une heure avant le raccord. Le premier recoupement sans queue est constaté à la même heure que le raccord sur ces 158 jours.

| Lecture masquée par la fermeture minute | BA cohorte pleine, TRAIN court | BA cohorte pleine, TRAIN long |
|---|---:|---:|
| TWIN | 54,521 % | 54,521 % |
| Raccord strict | 54,190 % | 54,309 % |
| Contradiction connue | 53,944 % | 54,241 % |
| Sans preuve par la queue | 54,529 % | 54,249 % |
| Raccord, largeur du chevauchement supprimée | 53,944 % | 54,241 % |

Le raccord gagne **+0,068 point** plutôt que **+2,847** face à la contradiction (TRAIN long, IC mensuel 95 % [−0,318 ; +0,434]). Ces deux comparaisons réentraînent le témoin sur des couvertures différentes ; l'écart n'est pas une décomposition additive. La contradiction conditionnée et le raccord sans largeur donnent des probabilités identiques à l’octet dans cet essai. Sur les seules 158 fermetures, TWIN atteint **58,864 %** et le raccord **56,445 %** : c’est un sous-groupe causal mais petit et non représentatif, pas une mesure de performance globale. La condition commune de raccord est connue avant l’origine ; ce diagnostic mesure le contenu du token au-delà de sa présence.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/bracketmatch_d1_751.py), [BA et Brier, dont diagnostics conditionnels](metrics.json). Deux répliques identiques des métriques et sorties privées. Pour vérifier l'égalité, comparer les colonnes `immediate_short` et `flat_short` puis `immediate_long` et `flat_long` de l'archive privée. Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bracketmatch_d1_751.py <sortie>`. Réserve 2022–26 fermée, aucun ordre, aucun résultat individuel publié.
