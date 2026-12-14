# VALID · La confiance relative au régime récent ne sait pas quand changer

Protocole préalable 6f14e3cbcde08bbf46b8332b5da7f93f6e15ad1b. TRAIN avec désaccord et historique suffisant 13 423 heures / 661 jours, MONITOR même dénominateur 26 279/1 095. Seuil 55 % sur risque d'erreur pondéré, sans cadence imposée ; repli sur CUT/TWIN quand le seuil n'est pas atteint. Les rangs 90 jours ignorent toute étiquette et ne lisent pas les marges futures.

| Bras | H+1 | réparées/nouvelles H+1 | J+1 | réparées/nouvelles J+1 |
|---|---:|---:|---:|---:|
| CUT/TWIN | 55,964 % | — | 55,062 % | — |
| Marge brute | 55,960 % | 0/1 | 55,429 % | 7/3 |
| Rang TRAIN | 55,960 % | 0/1 | 54,964 % | 0/1 |
| Rang récent | 55,964 % | 2/2 | 55,062 % | 0/0 |
| Rang récent retardé d'une semaine | 55,950 % | 20/23 | 55,062 % | 0/0 |

Le meilleur point estimé est le témoin en marge brute : +0,367 point à J+1 pour seulement dix bascules, surtout en 2021 ; quantiles mensuels appariés [−0,108 ; +0,908]. Le rang récent remplace ces rares bascules par l’abstention à J+1 et n’améliore pas H+1. Aucun résultat confirmé, réserve fermée.
