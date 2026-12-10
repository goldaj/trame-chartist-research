# WORLD · Décider le contenu et l’état ensemble change peu le résultat
On réutilise les probabilités gelées. Au lieu de prendre l’état le plus probable, puis son contenu en cas de nouveauté, on compare directement la probabilité de chacun des 30 résultats complets du bloc. Un état nouveau très probable peut rester moins plausible que « reconduit » si ses 27 contenus se partagent la masse. Aucun poids n’est réappris, le score logarithmique des probabilités ne change pas.

| Horizon | Décision historique | Nouvelle première option | Dans les 5 premières options | Dans les 20 premières options |
|---|---:|---:|---:|---:|
| H+1, 6 599 transitions | 143 | 145 | 540 | 1 550 |
| J+1, 274 transitions | 6 | 6 | 24 | 64 |

Seulement **sept décisions horaires changées**, toutes dans le bloc ETH/BTC. À chaque horizon, **aucun des 17 cas avec annonce macro** ne figure dans les 20 premières options. La recherche de ces listes est exacte sous la factorisation du test ; elle ne tient pas compte d’une dépendance supplémentaire entre blocs. La couverture d’une liste de 20 n’est ni l’exactitude d’une prévision unique ni le score de direction BTC. Les deux mots horaires gagnés ne justifient pas de promouvoir ce décodeur comme percée.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_joint_decision.py) · [Agrégats](metrics.json). Deux exécutions identiques, mini-cas comparé à l’énumération cartésienne ; aucune donnée par cas publiée ni réserve ouverte. Passer les archives WORLDHOUR puis WORLDTOKEN en arguments.
