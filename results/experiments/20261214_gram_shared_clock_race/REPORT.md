# GRAM : une horloge commune peut certifier l’ordre sans certifier l’heure UTC

| Retard propre maximal | Ordre ou égalité certifiés si décalage commun | Avec deux marges indépendantes | Ordre nominal non garanti |
|---|---:|---:|---:|
| 0 pas | 25/25 | 0/25 | 0/25 |
| 1 pas | 12/25 | 0/25 | 13/25 |
| 2 pas | 6/25 | 0/25 | 19/25 |

Une erreur commune s’annule dans la différence des deux heures mais pas dans la date de réception absolue. La clôture à l’horloge externe doit attendre au plus tard `max(a,b)+2+W` pour garantir que les deux informations sont arrivées, quel que soit leur ordre. Les intervalles marginaux sont trop prudents dans la grille ; considérer les retards propres comme identiques rendrait au contraire des verdicts trop affirmatifs. Si la composante commune n’est pas attestée, revenir aux marges indépendantes. Les unités ne sont pas des secondes mesurées. Aucun score ni marché. Rejouer `python check.py`.