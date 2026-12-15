# GRAM — Une clôture nominale ne prouve pas une clôture reçue

Fixture de 16 cas. À 12 h, la barre A a une fin nominale à 12 h mais peut arriver après la prévision, à égalité sans être encore visible, ou avec un horodatage impossible. La barre B commence à 12 h : un adaptateur peut déjà la retourner, sans qu’elle soit fermée. Le contexte exact identifie la barre et sa valeur, pas uniquement un signe qui pourrait coïncider.

| Règle | Contextes exacts | Fausses disponibilités | Contexte change si on modifie B partielle |
|---|---:|---:|---:|
| Étiquette d’ouverture seule | 0/16 | 16/16 | 16/16 |
| Clôture nominale seule | 4/16 | 12/16 | 0/16 |
| Clôture cohérente et ordre de réception certifié | 16/16 | 0/16 | 0/16 |

La comparaison distingue exactement le filtrage de barre partielle et la preuve d’arrivée. La fin de bougie est un seuil nécessaire ; elle ne mesure pas à quelle prévision cette bougie était connaissable. Pour une égalité d’horloge, garder un ordre minimum journalisé (sur le même flux d’événements que l’émission) ; en cas de preuve absente, ne pas inventer d’ordre. Ce test n’établit aucune latence, aucune erreur du bot et aucun score BTC.

[Protocole avant mesure](PROTOCOL.md) · [Agrégats](metrics.json) · `node check.js`.
