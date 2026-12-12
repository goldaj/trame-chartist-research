# GRAM · Même contradiction, rareté très différente selon les comptes

[Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](METRICS.json). Le comptage exact des heures de première contradiction correspond à l’énumération des **6 561 mots fictifs**, regroupés en 108 classes « histogramme + dernier signe ». L’heure sans fermeture est conservée à part. À 24 heures et six votes nets :

| Comptes, dernier signe fixé | Part des permutations qui ferment |
|---|---:|
| 12 hausses, 12 baisses, se termine en baisse | 3,14 % |
| 19 hausses, 5 baisses, se termine en hausse | 92,43 % |
| 24 hausses, se termine en hausse | 0 % |

L’ancienne lecture commune « contradiction présente » confond un ordre rare et un ordre banal. Ce comptage donne un témoin exact qui garde les mêmes comptes et le même dernier signe, à opposer au simple retournement du parcours. Une future caractéristique pourrait quantifier la rareté conditionnelle de l’heure de fermeture ; elle ne doit pas voir l’histogramme du jour final tant que le jour est ouvert. Préserver un contrôle alimenté avec les comptes seuls. Les permutations ne sont pas un modèle du marché et aucune amélioration prédictive n’est mesurée. Pas de donnée réelle ou de modification du recensement. Rejeu : `node check.js`.
