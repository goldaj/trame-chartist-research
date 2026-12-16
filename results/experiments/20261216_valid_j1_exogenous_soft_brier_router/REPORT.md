# VALID — Le mélange probabiliste J+1 ne reproduit pas son gain

| Bras | 2020 Brier ↓ | 2021 Brier ↓ | 2020 direction | 2021 direction |
|---|---:|---:|---:|---:|
| TWIN | 0,243257 | **0,249911** | 56,652 % | **55,698 %** |
| 25 % fixe sur support | 0,241414 | 0,250397 | 57,534 % | 52,929 % |
| Routeur 4 sources | 0,239660 | 0,250682 | 58,436 % | 55,684 % |
| Identique avec vérité retardée 7 j | 0,239942 | 0,251009 | 58,113 % | 55,671 % |
| Routeur sans information des filtres | **0,238919** | 0,250484 | **59,555 %** | 54,855 % |

Même cohortes : 366/365 clôtures cibles BTC Bitstamp. Le routeur réduit l’erreur Brier de 1,48 % sur 2020, mais l’augmente de 0,31 % en 2021 (bootstrap mensuel du gain absolu : [−0,00124 ; +0,00877] et [−0,00204 ; +0,00044]). Face à la règle fixe à 25 %, les intervalles comprennent également zéro. Les variables externes n’apportent rien de répliqué. Pour le routeur à quatre sources, 33 réparations/28 dégradations puis 1/1 ; 247 puis 69 origines exposées. Le témoin sans information externe conserve le masque commun d'éligibilité des quatre sources.

Le précontrôle UTC (les trois fixtures) et l’invariance sous inversion des vérités futures ont passé. Pas de nouvelle recherche de seuil, pas de test indépendant ni d’emploi de la réserve 2022–26.

Rejouer en utilisant les trois fichiers d'entrée du volet [fusion de quatre filtres](../20261216_valid_j1_four_exogenous_gate_fusion/REPORT.md) : `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py` depuis la racine du dépôt et avec les mêmes caches vérifiés.
