# D1 · Le vote des dernières heures ne change pas la prévision du lendemain

Sur **365 jours** de 2021, les trois agrégats de signes CUT gardent exactement **TWIN 55,698 %** après choix d’un coefficient nul sur TRAIN 2017–20. Le désaccord est présent sur 125 jours, et le vote horaire est non nul sur 318 : ce n’est pas une absence de données, c’est un refus d’ajustement pour ce décodeur.

Les mêmes 48 éditions horaires consécutives sont requises pour comparer l’agrégat récent et celui du jour précédent. Sur TRAIN, 1 455 des 1 461 origines les possèdent ; aucun trou comblé. Une heure de marge avant l’origine quotidienne, cinq perturbations du futur laissent les sorties passées identiques, et les trois contrôles UTC passent. La consultation d’une sortie précédemment émise ne donne pas sa cible, et ne rend pas les 24 votes indépendants.

`OPENBLAS_NUM_THREADS=1 python run.py TWIN.npz CUT.npz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json). Réserve fermée ; pas de performance en direct revendiquée.