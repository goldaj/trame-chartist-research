# D1 — Le volume qui précède l’amplitude ne donne pas un gain stable

| Bras | 2020 direction | 2021 direction | 2020 Brier ↓ | 2021 Brier ↓ |
|---|---:|---:|---:|---:|
| TWIN | 56,652 % | **55,698 %** | 0,243257 | **0,249911** |
| Coïncidence même heure | 57,205 % | 51,738 % | 0,240624 | 0,252279 |
| Précédence volume/amplitude | **59,121 %** | 52,421 % | **0,240587** | 0,250121 |
| Rotation de huit heures | 54,710 % | 52,313 % | 0,243916 | 0,253918 |

Sur **366/365 mêmes origines BTC**, le terme d'ordre change le token sur 239/218 face au témoin. Il répare/dégrade **43/38** décisions en 2020, **29/41** en 2021. L’écart de précision équilibrée préspécifié contre TWIN est de +2,469 points en 2020 (intervalle par mois [−3,280 ; +8,121]), puis −3,276 points en 2021 ([−7,952 ; +1,063]). Le Brier est meilleur que la rotation en 2021 mais pas que TWIN. Aucun critère de progrès directionnel n’est rempli.

Les seules bougies utilisées pour le token sont celles de la journée UTC terminée ; une vraie réponse ne met à jour le compteur qu’après clôture. Les contrôles UTC et la fixture de précédence et d'égalité passent. Ni réserve 2022–26 ni ajustement rétrospectif. Rejouer avec le parent et le loader épinglés dans le [test des arcs D1](../20261216_d1_chord_arc_token/REPORT.md), depuis la racine : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`.
