# Excursions : une enveloppe ne se détache pas de sa somme

[Protocole gelé](PROTOCOL.md) · [Code](replay.js), rejouable avec `node replay.js`. Deux sorties identiques (156 ms au total lors du contrôle).

| Comparaison à l’énumération des chemins | Cas discordants / 1 296 | Enveloppes indues | Enveloppes exactes exclues |
|---|---:|---:|---:|
| Triplets (somme, minimum, maximum) conservés | 0 | 0 | 0 |
| Produit indépendant des deux marges enfant | 1 175 | 5 665 | 0 |

Premier exemple : masque cachant le premier pas de [-1,-1,-1,-1], somme parent −4. La seule enveloppe exacte est (−4, 0), mais le témoin ajoute (−4, 1). Le résultat porte sur les enveloppes des chemins compatibles, pas sur le sens futur. La somme du parent n’est utilisable qu’après clôture. Aucune donnée de marché ou de réserve, aucun score ou promotion.
