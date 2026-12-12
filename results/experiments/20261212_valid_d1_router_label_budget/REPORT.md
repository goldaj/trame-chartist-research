# D1 : exiger des exemples résolus réduit encore le plafond du petit pool

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Pool source](../20261212_d1_preq_router_panel/REPORT.md). Intégrité du fichier fixe, 1 826 origines, trois candidats sur 61 plis, purge et horloge logique vérifiées. Reste la simulation archive : pas d’heure de réception historique attestée.

| Minimum de réparations **et** de dégradations déjà résolues | Première origine éligible | Dates éligibles | Désaccords éligibles | Erreurs réparables | Plafond sans dégrader |
|---|---|---:|---:|---:|---:|
| 20 | 2017-12-03 | 1 489 | 123 | 49 | 57,190 % |
| 30 | 2018-04-24 | 1 347 | 99 | 38 | 56,614 % |
| 50 | 2019-11-12 | 780 | 50 | 17 | 55,427 % |

Le calcul suppose le label résolu à la clôture puis exclut les vingt jours de garde ; à la dernière origine, 68 réparations et 112 dégradations du pool sont disponibles. Sans minimum, plafond descriptif 58,309 % ; avec 30 observations de chaque type, seules 38 des 69 bonnes corrections demeurent accessibles. Un seuil d’entraînement ne crée pas de nouvelles erreurs réparables. Il faut d'abord une meilleure couverture historique d’exemples **utiles**, puis une vérification qui ne confonde pas correction disponible et correction détectable.

Aucun modèle ni choix fait entre ces seuils, aucune réserve. Rejeu CPU un fil avec le fichier privé régénéré par le pool source (empreinte contrôlée par le vérificateur). Aucun résultat par date de marché publié hors les dates d’entrée sous les minima.
