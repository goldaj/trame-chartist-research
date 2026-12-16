# GRAM · Le découpage adaptatif passe le changement de régime synthétique

| Même budget : deux lectures | Incréments persistants | Uniforme | Incréments alternants | Rappel des vraies dates, alternant |
|---|---:|---:|---:|---:|
| Paire fixe choisie en persistance | 70,77 % | 65,66 % | 64,66 % | 20,60 % |
| Arbre adapté à la persistance | 88,34 % | 83,66 % | 80,77 % | 45,85 % |
| Arbre entraîné sans privilégier une trajectoire | 88,16 % | 84,13 % | 81,87 % | 51,30 % |
| Arbre choisi en connaissant le régime alternant | 86,87 % | 83,78 % | 83,14 % | 50,02 % |

Les trois premières colonnes sont des fréquences d’issues certifiées, non des scores prédictifs. Le changement de régime coûte 7,58 points à l’arbre spécialisé. Le témoin uniforme ne lui concède que 0,19 point dans son régime d’origine et récupère 1,10 point dans le régime inverse, avec 5,45 points de rappel supplémentaires pour les coupures. Optimiser toutes les issues peut réduire le rappel des coupures : le dernier arbre illustre ce compromis. Toutes les trajectoires compatibles restent prises en compte : le poids ne rend jamais certaine une date ambiguë. La sélection des arbres utilise le catalogue complet, pas un marché ni une réplication indépendante.

Pour le pilote réel, comparer d’abord un arbre sans spécialisation de régime à un plan fixe, avec la même quantité de données visibles, avant d’ajouter un détecteur. [Protocole](PROTOCOL.md) · [Code](check.js) · [Résultats](results.json), réexécution : `node check.js`.
