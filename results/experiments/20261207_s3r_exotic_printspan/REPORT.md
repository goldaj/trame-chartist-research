# H1-304 PRINTSPAN : le détail des transactions se recoupe sur deux autres journées

[Protocole](../../../research/s3r_exotic/PROTOCOL_304_PRINTSPAN.md) gelé à `cb49759e185229785ac094646223915b4d0c0685` ; samedi 5 et mercredi 16 janvier 2019, hors premier jour férié. Quatre requêtes Binance spot BTC/USDT au total, 6,28 Mo de ZIP pour deux dates, empreintes vérifiées. 48 heures sur 48 concordent avec les bougies (chacun des neuf champs), soit 72 heures avec le pilote. 2 880 minutes présentes et pas de saut d'identifiant ni d'inversion dans chacun des nouveaux fichiers.

| Médiane des heures de la journée | Samedi 5 janv. | Mercredi 16 janv. |
|---|---:|---:|
| Part du volume au-dessus ou à égalité du seuil du haut décile de taille d’agrégat | 62,51 % | 59,46 % |
| Part des impressions dans les 5 dernières minutes | 7,69 % | 8,22 % |
| Part des transactions source regroupées au-delà de la première | 4,30 % | 4,83 % |

Ces trois colonnes sont des propriétés internes au flux qui ne se reconstruisent pas à partir d'une bougie. Cela ne montre ni avantage directionnel, ni effet du jour de semaine ; seulement deux dates nouvelles d’une même place, horloge échange. Pour un futur pilote, étendre les lots prédéclarés et considérer la taille d'un lot **relative** aux autres dans la fenêtre, sans utiliser le seuil sur une heure incomplète. Prévoir prix/volume seuls et retard minimal imposé comme témoins.

`python -m research.s3r_exotic.printspan_h1_304 --out exotic304` ; deux replays CPU identiques. Aucun fit, aucune réserve ni transaction publiée.
