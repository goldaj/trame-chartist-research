# GRAM · Le vrai découpage s’inverse si sa phase change

Sur 25 000 trajectoires TEST indépendantes, on impose une phase cachée qui alterne le signe informatif entre positions paires et impaires. Cible future distincte, corrélée à l’état latent mais bruitée. Le modèle a appris sur la phase fixe.

| Score équilibré | Phase identique | Phase inversée | Phase variable |
|---|---:|---:|---:|
| Histogramme | 50,12 % | 49,88 % | 50,03 % |
| Parité normale | **70,01 %** | 29,91 % | 49,72 % |
| Tables croisées à l’évaluation | 30,05 % | **70,21 %** | 50,31 % |
| Repère externe préalable fiable à 80 % | 62,29 % | 62,52 % | **62,40 %** |
| Repère aléatoire | 50,29 % | 50,08 % | 50,33 % |

Une phase validée avec les réponses est facile à retrouver après coup. Pour changer le découpage à bon escient, il faut un **repère observable avant la fenêtre** ; la fixture le fournit par construction et illustre l’effet, elle ne prouve pas qu’il existe au marché. Le repère est une entrée supplémentaire, pas un avantage à information égale. Le [contrôle BTC](../20261214_d1_parity_crossed_monitor_tables/REPORT.md) ne montre pas de transfert stable entre périodes. `node run.js`.
