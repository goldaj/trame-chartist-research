# VALID : sept sorties Fed ne concentrent pas davantage d’erreurs que des dates voisines

| Horizon | Origines | Erreurs de la référence | Témoin local P5 / P50 / P95 |
|---|---:|---:|---:|
| H+1 CUT, fenêtre 24 h | 168 | 73 | 70 / 77 / 84 |
| J+1 TWIN, fenêtre 3 j | 21 | 10 | 7 / 10 / 13 |

Chaque date témoin conserve le jour de semaine et l’heure UTC, au sein de ±7/14 jours ; 4 096 tirages horaires retenus, 3 564 quotidiens après rejet de 532 tirages à origines superposées. Les faux calendriers n’ont pas vocation à prédire. Ils montrent que les sept événements fériés qualifiés, pris seuls, ne se distinguent pas comme horloge d’erreurs CUT/TWIN sur cette comparaison. Certaines fenêtres témoins peuvent elles-mêmes coïncider avec une autre sortie Fed ; ce n’est donc pas un test de l’effet global des publications. Ce test n’utilise aucun chiffre de bilan, aucune heure non attestée et aucun label réservé. Arguments : artefacts gelés CUT H+1 et TWIN J+1, empreintes dans le script.
