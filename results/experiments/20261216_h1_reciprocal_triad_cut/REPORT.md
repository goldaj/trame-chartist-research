# H1 — La réciprocité des transitions change les tokens sans améliorer CUT

| Bras | 2020 | 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | **53,807 %** |
| Arc inverse | 55,710 % | 53,019 % |
| Arc répété | 55,485 % | 53,425 % |
| Temps fixe de trois heures | 55,540 % | 53,490 % |

Sur 8 760 origines par lot, chaque découpage utilise 36 symboles. L'arc inverse et la répétition donnent des symboles différents à 5 954 et 5 824 origines, mais la variante adaptative fait moins bien que CUT (écarts −1,120 et −0,788 point; intervalles mensuels [−1,715 ; −0,619] et [−1,423 ; −0,160]). Elle crée respectivement 572 et 899 erreurs contre 476 et 830 corrections. Son Brier est aussi moins bon : 0,245497 / 0,248976 contre 0,244244 / 0,248220.

La médiane ne lit que les douze amplitudes antérieures à l’heure symbolisée, la coupe fixe est ancrée à l’heure absolue, et le fragment ouvert est calculé dans une fenêtre réinitialisée. Les contrôles de symétrie des noms et des préfixes passent. Les clés de sortie `changed_by_rotation` et `nontrivial` indiquent ici les différences de symboles de la réciprocité avec répétition et temps fixe, respectivement. Aucune réserve ouverte. `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, [parents épinglés](../20261216_h1_eth_prewarm_90day/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
