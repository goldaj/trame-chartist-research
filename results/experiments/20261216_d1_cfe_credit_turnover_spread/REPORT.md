# D1 — La rotation du crédit CFE HY/IG n’améliore pas la direction BTC

| Token (mêmes origines BTC, repli TWIN hors support) | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Côté TWIN seul, résidu appris | 53,195 % | 53,156 % |
| Crédit haut rendement seul | 54,617 % | 53,237 % |
| Crédit de qualité IG seul | 54,683 % | 54,320 % |
| Crédit HY et IG conjoint | 55,091 % | 50,990 % |
| Conjoint, une édition plus ancienne | 55,499 % | 49,866 % |

Le code conjoint répare/dégrade **25/24 puis 22/39 décisions**. Écart de direction 2021 contre TWIN −4,708 points (intervalle par mois [−7,459 ; −1,802]). Il améliore le Brier en 2020 (0,242719 vs 0,243257) mais le dégrade en 2021 (0,254468 vs 0,249911). Le passage en repli par absence des deux jambes simultanées limite le support à **178/366 origines en 2020** ; il couvre 365/365 en 2021. Une vraie ligne à volume zéro reste exploitable tant que l’intérêt ouvert est positif : il ne s’agit pas du nombre de journées où les deux volumes négociés sont positifs.

Le contrôle UTC passe. L'édition CFE n'est jointe qu'après la garde indicative, encore sans preuve historique de réception. Aucun signal retenu, aucune réserve lue ; les données sont de l’activité de contrats, pas des niveaux ni des spreads de prix. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Provenance](../20261216_world_cfe_cross_product_coverage/REPORT.md).
