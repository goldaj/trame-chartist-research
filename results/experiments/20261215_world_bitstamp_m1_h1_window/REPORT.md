# WORLD — Les 60 minutes reconstruisent exactement l’heure Bitstamp testée

Deux réponses publiques BTC/USD, borne **1er janvier 2021 à 12:59:59 UTC**, option excluant la bougie courante ouverte, en utilisant l’API actuelle. L’heure de timbre 12:00 est accompagnée des 60 minutes horodatées 12:00 à 12:59. Aucun trou, aucun doublon. Les quatre champs de prix de l’heure égalent exactement ceux reconstruits depuis les minutes et la somme décimale du volume égale le volume de l’heure : **5 champs sur 5**. Aucun niveau n’est publié.

Cela renforce l’interprétation du [test de borne](../20261215_world_bitstamp_ohlc_end/REPORT.md) : le champ 12:00 correspond ici à **l’ouverture** de l’intervalle [12:00,13:00), pas une disponibilité du résumé à 12:00. Même en demandant à 12:59:59 rétrospectivement, l’API renvoie le résumé de l’heure entière. Pour tout verdict à 12:00, masquer cette ligne ; à 13:00, exiger un reçu effectif si on veut une garantie d’horloge.

**Ce n’est ni une mesure de latence en 2021, ni une validation des archives complètes.** Une seule heure, consultée rétrospectivement. Étendre un prochain test à des cas de minutes manquantes avant d’admettre des reconstitutions par défaut. [Doc Bitstamp](https://www.bitstamp.net/api/) · [Protocole avant appels](PROTOCOL.md) · [Code](check.py) · [Résultats](metrics.json).
