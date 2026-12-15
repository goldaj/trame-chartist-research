# VALID H+1 — Les petits écarts de volume ne changent pas les tokens des deux têtes figées

Deux têtes d’amplitude, Mouvement et Récurrence, même sens CUT, poids et normalisation TRAIN figés. On borne le ratio de volume entre deux sommes de 24 heures puis on vérifie que le gagnant du token reste devant ses trois concurrents pour toutes les valeurs admissibles. Les autres entrées, dont le dernier token, ne changent pas.

| Cohorte | Fenêtres admissibles | Tokens certifiés par modèle à ±1e−8 BTC par barre | À ±1e−4 BTC par barre |
|---|---:|---:|---:|
| 2018–19 | 17 520 | 17 520 | 17 520 |
| 2020–21 | 17 519 | 17 519 | 17 519 |

Les deux modèles ont les mêmes comptes, sans bascule aux bornes. Une heure test de 2020–21 est exclue car son contexte n’est pas complet : le certificat ne concerne pas un repli uniforme. La deuxième tolérance est un stress hypothétique, **pas** un intervalle fourni par l’exchange. En particulier, les [69 heures de comparaison d’archives](../20261215_world_bitstamp_receipt_skew_audit/REPORT.md) ne garantissent pas une erreur aussi petite sur toutes les données d’origine.

Cela répond à un risque précis : un petit arrondi à l’inférence, sur ce ratio agrégé, a peu de chances d’expliquer le gain de token observé. Cela ne couvre ni des trades manquants de taille inconnue, ni la normalisation à réajuster, ni une tête en ligne qui changerait de poids, ni la grammaire Volume signé J+1 qui utilise des seuils. Pas de score marché supplémentaire ni réserve. [Protocole avant mesure](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
