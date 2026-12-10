# VALID — le repli n'explique pas à lui seul l'échec de D1-930

Sur les 1 826 dates communes, 234 (12,81 %) ont une clôture valide, 1 592 basculent sur impossibilité. Contribution à l'écart de précision équilibrée de toute la cohorte, en points :

| Entraînement | Comparé à | Clôture valide | Repli |
|---|---|---:|---:|
| Long | TWIN | −0,823 | −0,812 |
| Long | Marges seules | −0,602 | −0,567 |
| Court | TWIN | −0,543 | −1,194 |
| Court | Marges seules | −0,365 | −0,669 |

Dans le long, les 234 jours de clôture valide expliquent environ la moitié de la baisse par rapport à TWIN (17 décisions améliorées, 36 dégradées), à peu près autant que les 1 592 autres jours. Dans le court, le repli explique davantage de baisse totale, mais chaque branche est négative contre les deux témoins. Retirer simplement le repli ou simplement les retours ne sauve donc pas les prévisions gelées. C'est une attribution, pas une estimation d'un autre modèle qui serait réentraîné.

Aucun nouvel ajustement ; cohorte et cibles vérifiées, deux exécutions identiques, réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_centered_errors.py`.
