# GRAM · Le premier du classement résiste au choix des proxys dans 847 cas sur 1 162

Comparer les rendements de l’or, du Brent et du S&P 500 sur **1 162 paires** de dates adjacentes dans les cinq séries. On garde l’indice fixe et on teste indépendamment les deux représentations [or spot/future](../20261211_world_gold_spot_future/REPORT.md) et [Brent spot/future](../20261211_valid_brent_spot_future/REPORT.md), soit quatre classements.

- **847 cas (72,89 %)** ont le même premier dans les quatre classements.
- **685 cas (58,95 %)** ont le même ordre complet.
- Dans **294 cas**, les bras tout spot et tout future donnent des premiers différents. Dans **21 cas supplémentaires**, ils semblent d'accord mais un bras mixte change le premier.

La lettre « premier » survit plus souvent que le classement complet. Le test par enveloppes et l’énumération des quatre bras coïncident ; un choix de source inconnu doit rester un état ambigu. Il ne s’agit pas de bornes sur un prix latent, ni d’observations prises à une même heure de marché. Avant usage prédictif, intégrer les contraintes de disponibilité et garder chaque identité de source.

Deux exécutions identiques, prix hors dépôt, aucune réserve. [Protocole](PROTOCOL.md) · [Code](compare.py) · [Agrégats](metrics.json).
