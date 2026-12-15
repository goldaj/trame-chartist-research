# H+1 — L’alerte de calibration n'améliore pas le sens

| Précision équilibrée | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT | **57,27 %** | **55,31 %** |
| Correcteur figé | 57,15 % | 55,04 % |
| Mémoire lente | 57,23 % | 55,06 % |
| Mémoire rapide | 57,05 % | 54,98 % |
| Mémoire rapide sur alerte, lente sinon | 57,22 % | 55,02 % |

17 520 heures par lot. La règle détecte 497 puis 355 alertes, mais parmi ses décisions effectivement changées, elle répare 352 puis 464 erreurs, en introduisant 362 puis 515. Aucune valeur centrale ne bat CUT. Le Brier est légèrement meilleur avec mise à jour lente (0,24324 vs 0,24356 et 0,24605 vs 0,24623) ; ces écarts descriptifs ne se traduisent pas en meilleures décisions directionnelles. Le bras lent fait aussi mieux que la bascule sur ce critère et sur la direction.

Une fixture de dérive déclenche l’alerte ; remplacer les réponses futures n'affecte pas les états précédents et les mises à jour ont la garde d'une heure. Ni seuil après MONITOR, ni réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
