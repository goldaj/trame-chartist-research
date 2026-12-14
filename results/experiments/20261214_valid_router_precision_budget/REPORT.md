# Passer à 60 % : combien d’inversions doivent être justes ?

Sur 26 279 heures et 1 095 jours, avec les références appariées **55,964 % H+1 / 55,062 % J+1**, voici la part de bonnes corrections que doit atteindre un sélecteur. Les pourcentages utilisent les poids des classes, pas les nombres bruts d'origines.

| Part totale des prévisions modifiée | Bonnes corrections H+1 | Bonnes corrections J+1 |
|---:|---:|---:|
| 5 % | 90,36 % | 99,38 % |
| 10 % | 70,18 % | 74,69 % |
| 20 % | 60,09 % | 62,35 % |

Le choix des algorithmes reste libre à chaque origine. Les taux ci-dessus ne sont **pas des scores mesurés** : à poids modifié f, le gain vaut f × (2 × précision des corrections − 1). Le hasard parmi les désaccords ne fait que **44,77 % / 45,30 %** de bonnes corrections. Le meilleur des deux groupes de marge (basse à H+1, haute à J+1) reste sous 48 % de bonnes corrections en tirage uniforme. Restreindre le menu à des corrections rarissimes impose donc une précision beaucoup plus forte, sans donnée indiquant que la marge seule suffit.

[Entrée agrégée gelée](../20261214_valid_common_errors_location/metrics.json), blob `75430568224bef0e135894922b206f0d8ecc4f78` au commit `caddad8ae665f18ff4094245fac396d6dac87011`. Rejeu `node budget.cjs metrics-diagnostic-figees.json`. Aucune période réservée ouverte, aucun nouveau modèle et aucun score confirmé ; ce calcul aide à concevoir un test de classement des erreurs, pas à sélectionner des paramètres après coup.
