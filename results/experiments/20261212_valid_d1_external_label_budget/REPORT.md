# D1 : avec les taux, 60 % exige encore un tri très précis

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Pool source](../20261212_d1_preq_external_complementarity/REPORT.md). 705 jours avec taux sur 1 826, purge de vingt jours au début de chaque mois UTC. 99 réparations et 114 dégradations inédites du seul supplément taux ; à la dernière origine, 95 et 108 déjà résolues dans l’historique admissible.

| Exemples résolus de chaque type exigés | Réparations supplémentaires macro accessibles | Plafond si seul le supplément macro doit avoir ce passé | Plafond si tout le pool doit avoir ce passé |
|---|---:|---:|---:|
| 20 | 65 | 61,700 % | 62,310 % |
| 30 | 51 | 60,962 % | 61,785 % |
| 50 | 40 | 60,394 % | 60,598 % |

Ces colonnes supposent de reconnaître toutes les bonnes bascules admissibles et de n'altérer aucune bonne réponse. Les minima sont trois diagnostics, pas des seuils choisis pour un prochain modèle.

Sur **l’union sans restriction**, les erreurs réparables pèsent 8,959 points équilibrés et les bonnes réponses potentiellement perdues 12,746 points. Pour atteindre 60 % depuis TWIN 54,521 %, un arbitre qui abîmerait **5 %**, **10 %** ou **20 %** de cette masse de bonnes réponses devrait respectivement détecter **68,3 %**, **75,4 %** ou **89,6 %** de la masse d’erreurs réparables. Formule : gain = réparations retenues × masse réparée possible − bonnes réponses perdues × masse menacée. En pratique les contraintes de labels réduisent encore le budget disponible. Cela précise le test à mener, pas une preuve de performance.

Pas de fit ou de seuil promu, aucun cas individuel, réserve fermée. Rejeu CPU un fil avec les mêmes sources épinglées que le rapport d’union.
