# VALID · Quatre lectures ne valent pas une confirmation

[Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](METRICS.json). Dans ce cas d'école, les blocs sont indépendants, de même poids pour chaque classe et tous les éléments d’un bloc partagent leur résultat. La probabilité est calculée par récurrence exacte en loi binomiale (arithmétique machine), vérifiée par énumération de 256 trajectoires. Une borne inférieure strictement au-dessus de 60 % apparaît au moins une fois avec les probabilités suivantes :

| Vraie précision du scénario | Une lecture à 52 blocs | 4 lectures sans correction | 4 lectures, α/4 chacune |
|---|---:|---:|---:|
| 58 % | 1,79 % | 4,25 % | 0,88 % |
| 60 % | **3,50 %** | **7,04 %** | **1,66 %** |
| 65 % | 14,04 % | 20,79 % | 7,00 % |

Au seuil, regarder quatre fois et annoncer la première réussite dépasse 5 % dans cet exemple. Pour TRAME, on peut continuer à chercher sans arrêter le travail, tout en séparant le suivi descriptif de la décision confirmatoire : geler candidat, échéance et règle avant la première observation indépendante, ne pas ajouter de lectures de validation non prévues. Ce test n’est ni le bootstrap TRAME, ni une recommandation de taille, ni un taux de faux positifs mesuré du projet. Aucune donnée ni réserve. Rejeu : `node check.js`.
