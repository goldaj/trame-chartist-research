# H1 — La vraie mémoire longue des transitions ne bat pas le dernier arc

| Bras | 2020, 8 760 heures | 2021, 8 760 heures |
|---|---:|---:|
| CUT local | **56,830 %** | **53,807 %** |
| Quatre états, mémoire de tous les arcs | 55,877 % | 53,505 % |
| Quatre états, dernier arc seul | 55,809 % | 53,618 % |
| Témoin à coupe fixe | 55,746 % | 53,424 % |

Cette fois, les mémoires longue et courte ne sont pas équivalentes. Les frontières diffèrent dans **531 et 582** fenêtres et les tokens finaux dans **376 et 401**. Le gain apparié de mémoire longue au-delà du dernier arc est pourtant de **+0,068 point** en 2020 (intervalle par mois [−0,201 ; +0,374]) et **−0,113 point** en 2021 ([−0,386 ; +0,175]). Sur les probabilités, aucune baisse du Brier face à la mémoire courte. Le résultat ne tient donc pas simplement au défaut d’expressivité du pilote ternaire.

Les clés `changed_by_rotation` et `nontrivial` indiquent ici les différences de tokens avec le dernier arc et la coupe fixe, respectivement. Le contrôle 012310 donne bien une frontière seulement en mémoire longue, et les contrôles d’ordre préfixe et de renommage passent. Aucun accès à la réserve. `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, [parents épinglés](../20261216_h1_eth_prewarm_90day/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
