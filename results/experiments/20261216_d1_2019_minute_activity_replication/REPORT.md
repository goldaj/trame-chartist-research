# J+1 — En répliquant sur 2019, le vote des minutes actives reste trop fragile
Réentraînement chronologique limité aux bougies M1 2018, avec embargo de vingt jours, 343 jours initiaux, puis une réponse ajoutée seulement après la clôture. Les mêmes **365 cibles 2019** sont utilisées pour tous les bras ; les paramètres viennent du protocole 2020/21, pas de 2019.

| Précision directionnelle équilibrée 2019 | Score |
|---|---:|
| TWIN | 52,500 % |
| Top 10 % des minutes actives | 52,633 % |
| Toutes minutes | 51,752 % |
| Même budget minute, décalé dans le jour | 50,639 % |

Les 120 directions modifiées du top volume se partagent en **60 réparations et 60 nouvelles erreurs**. Le gain de précision équilibrée de **0,132 point** ne se traduit donc pas par davantage de directions justes au total. Brier moins bon que TWIN (0,25225 contre 0,24932), avec intervalle par mois incluant zéro. Ce lot ne renverse pas les résultats 2020 et 2021, où le top volume perdait face à TWIN. Aucun pooling ni sélection a posteriori.

2019 est une réplication exploratoire, pas un futur lot indépendant. Contrôle UTC et mutation future vérifiés. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Parent 2020/21](../20261216_d1_active_minute_sign_vote/REPORT.md). Réserve fermée.
