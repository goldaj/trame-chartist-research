# Première qualification : file Bitcoin avant confirmation

Le [producteur](https://jochen-hoenicke.de/queue/) précise que ces observations proviennent d’un seul nœud. Les deux requêtes historiques ont répondu HTTP 200 : [2017](https://johoe.jochen-hoenicke.de/queue/2/db.php?s=1513598400&e=1513598700&i=1) et [2021](https://johoe.jochen-hoenicke.de/queue/2/db.php?s=1636545600&e=1636545900&i=1). Le corps est une enveloppe JSONP parsée comme données, jamais exécutée.

| Fenêtre à 12 h UTC | Minutes couvertes | Éléments par tableau | Plus grand intervalle interne |
|---|---:|---:|---:|
| 2017-12-18 | 5/5 | 58 | 61 s |
| 2021-11-10 | 5/5 | 58 | 61 s |

Trois tableaux d’entiers par instant dans les deux fenêtres. Les dates ont des décalages de quelques secondes après chaque minute ; ne pas les rendre disponibles au début de la minute. Pour l’étude, ajouter une minute de latence modélisée puis aligner sur la prochaine origine autorisée. Ces échantillons ne prouvent ni la couverture intégrale de 2017–2021, ni la stabilité historique des seuils de frais. Il reste à qualifier l’ordre des tranches et les changements de nœud/configuration. Aucun score BTC.
