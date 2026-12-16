# GRAM — Apprendre l’amplitude peut déplacer le token le plus probable, pas la direction marginale

Pour une direction (D) et une classe d’amplitude (A), la loi du token est `P(D,A) = P(D) × P(A|D)`. Si l'amplitude est réapprise sans modifier `P(D)`, sommer les nouvelles probabilités de tous les tokens de même direction retrouve exactement les anciennes probabilités de cette direction. Prendre le sens du **seul token joint le plus probable** ne fait pas cette somme et peut basculer.

| Probabilité de hausse fixée | Paires de lois d’amplitude | Désaccord du sens modal avec la marginale |
|---|---:|---:|
| 45 % | 4 356 | 1 215 (27,89 %) |
| 55 % | 4 356 | 1 215 (27,89 %) |
| 65 % | 4 356 | 153 (3,51 %) |

Exemple après une seule clôture connue : la hausse reste à 55 % et chaque amplitude haussière garde 18,33 %. Au départ chaque amplitude baissière vaut 15 %. Ajouter un seul token de baisse forte au compteur conditionnel baissier (de [1,1,1] à [1,1,2]) fait monter la probabilité jointe du token de baisse forte à 22,5 %. Le token modal devient baissier sans nouvelle information sur la probabilité de la direction. Les proportions dans la grille exhaustive ne décrivent aucun marché. Pour un prochain test en ligne, utiliser le mode joint pour la cible **token exact**, et la marginale pour noter la **direction**, puis journaliser séparément leurs désaccords. L’alphabet du token déjà noté ne change jamais rétroactivement. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Résultats](results.json).
