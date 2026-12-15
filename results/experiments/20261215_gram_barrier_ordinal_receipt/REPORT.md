# GRAM — Une heure affichée ne suffit pas à ordonner les réceptions

**Sur fixture : le curseur du journal restitue les 192 contextes évaluables, sans lire le suffixe.** À égalité d’horodatage, la règle UTC stricte est sûre mais perd de l’information ; la règle inclusive invente de la disponibilité.

| Frontière | Reconstruction exacte | Stable après mutation du suffixe | Reconstruction si les deux entrées sont arrivées |
|---|---:|---:|---:|
| Horodatage strict | 96/192 | 192/192 | 0/32 |
| Horodatage inclusif (non causal en général) | 32/192 | 32/192 | 32/32 |
| Curseur de réception | 192/192 | 192/192 | 32/32 |

192 des 384 permutations et combinaisons affichées sont écartées car la cible est déjà arrivée à la décision. Inverser le canal cible seul n’affecte aucun des trois encodeurs. Dans les 32 cas à deux entrées reçues, aucun élément futur de contexte n’existe, d’où le contrôle commun au curseur et à l’inclusion.

**Pour la boucle de TRAME :** journaliser le curseur lu lors de l’émission ; comparer avec le curseur de réception (dans le même journal) et ne marquer la cible observable qu’à sa propre réception. Une date de bougie ou de publication, un numéro de séquence par fournisseur ou un rang réinventé après coup n’est pas ce curseur global. S’il manque, garder la règle conservatrice et publier la quantité d’entrées ainsi écartées. Un ordre dans le journal teste la disponibilité pour ce pipeline, pas l’ordre réel des événements à la source.

Pas de score de direction, de données de marché, d’entraînement ni de changement des bras H+1/J+1. Rejouer avec `node check.js` ou inclure la fonction `run()` dans un moteur JS. [Protocole avant mesure](PROTOCOL.md) · [Données agrégées](metrics.json).
