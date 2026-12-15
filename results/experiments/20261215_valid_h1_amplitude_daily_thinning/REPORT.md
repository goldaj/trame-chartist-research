# VALID H+1 — Raréfier les réponses réduit le gain du contexte d’amplitude

Mêmes tâches et **4 380 prévisions** par lot, aux six heures fixées. Seuls changent les labels utilisés pour les fréquences roulantes. L’état d’entrée horaire et cinq niveaux de la cible sont conservés.

| Baisse du score de distribution apportée par le contexte | 2018–19 | 2020–21 |
|---|---:|---:|
| Apprentissage avec tous les retours horaires | 0,00932 | 0,00491 |
| Apprentissage avec un seul retour par jour, même heure | 0,00502 | 0,00108 |
| Différence de gains | **0,00429** | **0,00383** |

Les deux interactions sont positives par mois appariés (IC [+0,00070 ; +0,00828] et [+0,00233 ; +0,00544]). Le gain du contexte raréfié ne dépasse pas clairement zéro sur 2020–21 ; les six heures ont chacune un gain central supérieur avec apprentissage dense. Sur le même lot récent, le score total du contexte dense est meilleur en valeur centrale, mais l'intervalle de l'écart des scores totaux contient zéro. La densité peut donc expliquer **une partie** de la faiblesse du contexte J+1, sans prouver que ce soit la seule cause : ici la cible reste horaire, et la raréfaction concentre les exemples sur une heure UTC.

Distribution d’amplitude seulement, aucune modification du sens ni lecture de réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
