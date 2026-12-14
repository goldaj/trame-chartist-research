# H1 · Une correction à partir des erreurs récentes fait perdre 0,81 point

Protocole préalable 9981d913ec62091e10aed262d2ebc693de14b4e2 ; 17 471 heures TRAIN, 26 230 éligibles sur 26 279 MONITOR, repli CUT pour les 49 sans fenêtre complète. Les labels réutilisés sont strictement antérieurs à l'origine; le bras retardé utilise un décalage supplémentaire de 24 heures.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier |
|---|---:|---:|---:|
| CUT | 55,964 % | — | 0,245204 |
| Résidus récents 3 h / 24 h | 55,158 % | 925 / 1 137 | 0,245736 |
| Mêmes résidus décalés de 24 h | 55,826 % | 651 / 688 | 0,245305 |
| Directions récentes seules | 55,210 % | 892 / 1 084 | 0,245714 |

Quantiles mensuels appariés 5–95 % contre CUT pour le résidu récent [−1,093 ; −0,517] point ; le placebo retardé inclut zéro [−0,332 ; +0,042]. La proximité avec le témoin « directions récentes seules » ne montre pas de valeur ajoutée à mesurer l'erreur de CUT dans cette correction additive. Pas un test de tous les modèles d'erreur, ni un candidat retenu. Réserve fermée.
