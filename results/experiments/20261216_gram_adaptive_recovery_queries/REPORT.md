# GRAM — Deux lectures choisies récupèrent plus de dates de coupure, mais pas toutes

| Après l’OHLC complet | Première issue déterminée | Dont coupure effectivement certifiée | Requêtes réalisées |
|---|---:|---:|---:|
| Lecture fixe des pas 3 et 5 | 4 165 / 6 561 | 267 | 8 980 |
| Lecture adaptative minimax | 4 363 / 6 561 | 593 | 9 136 |

Le plafond est deux lectures par chemin dans les deux bras, avec arrêt anticipé si la réponse est déjà certaine. Le bras adaptatif identifie **198 issues de plus**, dont **326 dates de coupure supplémentaires**, et perd 128 certifications d’absence de coupure en contrepartie. Il utilise aussi 156 lectures de plus (1,39 par chemin contre 1,37); on ne peut pas attribuer le résultat à un budget d’accès effectivement identique. Pour chaque branche, le nouvel ensemble de dates reste inclus dans le précédent et tous les chemins compatibles sont conservés.

Le choix adaptatif ne voit que l'OHLC déjà clôturé et les points anciens qui lui ont été montrés, pas le chemin vrai caché. Ce n'est pas un droit de redater un token, ni une recommandation de télécharger un autre flux en marché. Application potentielle : quand deux flux H1 ont des archives plus fines, prioriser les points qui lèvent une ambiguïté identifiable et dater le nouveau certificat quand les données arrivent. Aucun score de marché. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Scores](results.json).
