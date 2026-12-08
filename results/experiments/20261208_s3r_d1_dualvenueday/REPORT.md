# D1-547 DUALVENUEDAY — le signe de J+1 est-il plus stable entre places ?

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/dualvenueday_d1.py) · [Audit horaire H1-632](../20261208_s3r_exotic_dualvenueaudit/REPORT.md)

**1 533 jours sur 1 826** disposent de deux journées de 24 bougies complètes pour calculer clôture à clôture aux mêmes heures UTC, sur Bitstamp BTC/USD et Binance BTC/USDT. 293 jours ne sont pas comparables. Sur le support commun, le label Bitstamp est reconstruit exactement, sans rien modifier à la cible.

Les signes divergent dans **36 jours (2,35 %)** ; dans **10 des 20 jours** où la variation absolue Bitstamp est inférieure à 0,05 %, contre 26 des 1 513 autres (1,72 %). À H1, l'audit précédent trouvait 7,4 % de désaccord mais sur un support distinct. Une comparaison brute de ces taux ne prouve pas un effet de l'horizon.

| Sortie figée | Label officiel Bitstamp, support commun | Lecture diagnostique Binance, même support |
|---|---:|---:|
| TWIN | 54,299 % | 54,455 % |
| D1-546, rimes corps–mèches | 51,950 % | 51,706 % |

En nombre de décisions, la variante perd 35 face à TWIN avec le signe officiel, 41 avec le signe Binance et 38 sur les seules directions concordantes. Le désaccord des cotations ne suffit pas à expliquer la perte. Cela ne valide pas les modèles sur une période indépendante : les deux places observent le même marché. Deux replays exacts, aucun ajustement ni accès réserve.
