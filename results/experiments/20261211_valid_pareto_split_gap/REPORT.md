# VALID — Recalcul des coupures efficaces par ordre des coûts

Le tri reproduit le test toutes paires dans **327 680** préfixes. Le changement de signe laisse toutes les positions exactes ; le renversement du temps les reflète autour du milieu. Aucun trou à quatre lettres : dans cette fixture, chaque premier trou à partir de cinq succède déjà à un état sans trou, donc la garde ne rajoute rien. Dans **12 922 des 19 098** mots qui ferment (67,66 %), le découpage médian en nombre de bougies est encore efficace ; un trou ne signifie pas que le milieu a disparu. Le futur test doit garder ce témoin.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/valid_pareto_split_gap.js).
