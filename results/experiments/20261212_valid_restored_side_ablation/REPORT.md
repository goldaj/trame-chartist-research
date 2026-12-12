# VALID : pas de preuve que le dernier côté restauré porte le gain H+1

2 856 heures appariées, novembre 2018–21, 21 blocs hebdomadaires. Les 261 restaurations à 5 min et 622 à 20 min ont chacune autant de masquages témoins appariés par année et fenêtre (789 origines ont au moins une restauration). Toutes les variantes gardent les informations de certitude.

| Bras | BA | Brier | Réparations / nouvelles erreurs vs CUT |
|---|---:|---:|---:|
| CUT | 55,881 % | 0,246214 | — |
| Parseur complet | 56,161 % | 0,246350 | 92 / 84 |
| Sans le dernier côté précisément où il est restauré, poids identiques | 56,021 % | 0,246403 | 88 / 84 |
| Sans le dernier côté dans autant de fenêtres non restaurées, poids identiques | 56,161 % | 0,246288 | 87 / 79 |
| Sans ce côté à l'entraînement aussi | 55,811 % | 0,246495 | 88 / 90 |

La neutralisation ciblée enlève quatre corrections nettes. À poids fixes, le complet mène de **+0,140 pt**, mais le bootstrap hebdomadaire apparié donne **[−0,159 ; +0,446] pt**. Face au témoin à même nombre de masquages, le score est à égalité à 0,001 point près, et la neutralisation ciblée aide en 2020 au lieu de pénaliser. Résultat descriptif compatible avec une contribution faible ou nulle et instable, pas une identification du mécanisme ni un gain établi. Tous les bras ont un Brier plus élevé que CUT. La sélection des masques provient seulement du hash de l'origine et de l'état causal des fenêtres.

Protocole avant score `f8f2499`. Le premier lancer a été arrêté **sur assertion avant calcul des scores** : l'index désignait le parseur sticky plutôt que le bras certain ; correction `e520f79`, aucune modification au protocole. Garde UTC passée et deux relectures CPU identiques. Depuis la racine des caches du test précédent : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. [Programme](check.py) · [Agrégats](metrics.json) · [Précédent](../20261212_h1_barrier_resynchronization/REPORT.md). Réserve fermée.