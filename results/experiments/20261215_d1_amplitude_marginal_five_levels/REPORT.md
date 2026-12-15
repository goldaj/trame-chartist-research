# D1 — Le gain sur l’amplitude H+1 ne se transpose pas à J+1

Deux lots complets (730/731 jours). Cinq niveaux d’amplitude et modèle TWIN inchangés. Pour la distribution d’amplitude, mélanger les deux sens avec les probabilités prévues, sans utiliser le sens réalisé. Score : moyenne des Brier sur quatre seuils, plus bas est mieux.

| Distribution marginale | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquence roulante, sans sens ni contexte | 0,19675 | **0,18983** |
| Fréquence roulante, mélangée par sens | 0,19704 | 0,19017 |
| Contexte par sens figé | 0,20022 | 0,19341 |
| Contexte par sens ajusté après chaque réponse | **0,19635** | 0,19218 |

Le contexte actualisé ne bat pas de façon répliquée la fréquence simple : écart de score (témoin moins modèle) +0,00040 [−0,00258 ; +0,00410], puis −0,00235 [−0,00408 ; −0,00044]. La log-loss marginale se dégrade aussi sur le lot récent. Sur le token complet, aucun gain répliqué vs fréquence simple. Les quatre contextes incomplets de chaque lot reviennent à la fréquence générale par sens, sans retirer de jour. Comparer prudemment avec H+1 : la taille du lot et l’évaluation conditionnelle vs marginale diffèrent. Aucune modification du sens, aucun accès à la réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
