# VALID · Les dates GLI ne se distinguent pas des mêmes jours voisins

Sur 731 jours, n’autoriser l’expert de pression qu’autour des huit publications GLI a produit **3 réparations et 2 nouvelles erreurs**, soit **+0,199 point** face à TWIN. Parmi les **65 536** configurations qui déplacent chaque fenêtre d’une ou deux semaines, donc gardent ses jours de semaine, **18,00 %** produisent un gain équilibré au moins aussi élevé, et **23,29 %** ont au moins autant de réparations sans plus de nouvelles erreurs.

Le plafond oracle du calendrier réel est 56,767 %. **7,81 %** des calendriers fictifs l’égalent ou le dépassent, s’ils connaissent eux aussi les réponses. L’effet apparent se concentre en 2020 : fenêtre réelle +0,731 point cette année-là, puis −0,267 en 2021. Aucun choix n’est retenu. Les permutations sont des témoins descriptifs de date, pas des événements indépendants ni une règle utilisable avant publication. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), commande `PYTHONPATH=. python check.py frozen_pressure.py frozen_parent.py frozen_loader.py`. Colonnes des comptes : réparations, torts, écart directionnel équilibré au repère, incrément du plafond oracle.
