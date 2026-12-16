# VALID — Fusionner quatre filtres externes ne stabilise pas J+1

| Direction équilibrée BTC, cohorte complète | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Pression si sources disponibles, sans aucune valeur | 61,102 % | 50,895 % |
| Pression si au moins deux signaux sur quatre | **57,791 %** | **55,109 %** |
| Même fusion avec valeurs retardées | 59,233 % | 54,574 % |
| VIX seul sur support commun | 57,468 % | 55,698 % |
| CFTC seul | 59,575 % | 51,751 % |
| Parité relative seule | 56,909 % | 55,965 % |
| Raidissement Treasury seul | 58,739 % | 54,280 % |

Support commun : 309 et 307 jours. Les valeurs ouvrent la pression sur 88 et 89 jours mais ne changent effectivement que 15 et 10 directions (9/4 corrections et 6/6 dégâts). Le retard ouvre sur 109 et 81 jours. Différence appariée de fusion immédiate sur fusion retardée : −1,442 point [−3,798 ; +0,728], +0,535 [−1,102 ; +2,198]. Le Brier est plus mauvais que celui du retard en 2020 et que TWIN en 2021. Le contrôle 61,10 % en 2020 n’utilise aucune des quatre valeurs et sa perte à 50,90 % en 2021 exclut d’y voir un progrès du sélecteur. Aucun ajustement des poids ni seuils.

Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`, précontrôle D1 et tests d’horloge des sources. Les règles et les sources sont les quatre pilotes [VIX](../20261216_d1_vix_curve_pressure_gate/REPORT.md), [CFTC](../20261216_d1_cot_net_change_pressure_gate/REPORT.md), [stablecoins relatifs](../20261216_d1_peg_crossing_pressure_gate/REPORT.md), [Treasury](../20261216_d1_treasury_bear_steepening_gate/REPORT.md). Les quatre informations n’impliquent pas quatre signaux statistiquement indépendants. Réserve fermée, aucun ordre.
