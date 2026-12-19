# 60 % sur le meilleur candidat : attention au nombre d’essais

[Protocole gelé](PROTOCOL.md) · [Code](replay.js). Deux rejeux identiques, `node replay.js`. Probabilité de voir au moins un candidat atteindre 60 % dans le modèle nul indépendant :

| Lot équilibré synthétique | 1 | 20 | 100 | 1 000 |
|---|---:|---:|---:|---:|
| 100 décisions | 2,844 % | 43,849 % | 94,418 % | >99,999 % |
| 364 décisions | 0,00619 % | 0,12378 % | 0,61739 % | 6,00514 % |
| 8 760 décisions | 6,48×10⁻⁷⁷ % | 1,30×10⁻⁷⁵ % | 6,48×10⁻⁷⁵ % | 6,48×10⁻⁷⁴ % |

Sur un lot indépendant, un seul candidat fixé à l’avance suit la première colonne, même s’il a été sélectionné sur le lot précédent. Exemple : pour 364 décisions, 219 bonnes sont nécessaires ; passer de 1 à 1 000 essais change la probabilité de 0,00619 % à 6,00514 %. Cela illustre pourquoi un meilleur score de recherche n’est pas confirmatoire. Les modèles et périodes TRAME ne sont pas indépendants ; ne jamais appliquer ces probabilités au marché ni lire la ligne 8 760 comme une mesure de significativité réelle. Aucun score de marché, aucune estimation de nombre effectif d’essais, réserve intacte.
