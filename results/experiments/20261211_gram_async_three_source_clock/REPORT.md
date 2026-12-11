# GRAM — Trois paires fraîches, jamais les trois sources ensemble

Sur **262 144** mots de six masques, la règle ferme **1 974** fois (0,75 %) après une réception commune antérieure. Relâcher vers l’union des sources donne **41 226** fermetures. À chaque vraie fermeture par trois paires, une propagation d’une fenêtre suffirait à fabriquer une disponibilité simultanée apparente : les trois paires distinctes occupent les trois fenêtres si aucune n’est triple. C’est une conséquence combinatoire, pas un effet à estimer sur BTC. La condition « dernière fenêtre non vide » ne change aucune frontière.

La variante marché devrait distinguer messages fraîchement reçus, données encore valables mais anciennes et source indisponible. Ne pas tirer les masques historiques de dates nominales ; l’audit d’un panel de vraies heures est un prérequis. Une variante sur activité de bougies n’est pas un substitut à des reçus. Aucun ajustement ni canon ajouté.

[Protocole](PROTOCOL.md) · [Métriques et exemple](METRICS.json) · [Code](../../../research/trame_parallel/gram_async_three_source_clock.js).
