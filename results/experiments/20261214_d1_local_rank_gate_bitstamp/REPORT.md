# J+1 : rang local, plus de choix n’implique pas plus de bonnes bascules

714 jours WARM, 730/730 jours MONITOR comparables. Les experts sont ceux du [test fixe](../20261214_d1_bitstamp_relative_volume_selector/REPORT.md), sans réajustement ; seules les règles de choix changent. En 2021 le natif est sélectionné 4 jours avec le seuil fixe, 190 au milieu du rang hebdomadaire, 189 à borne stricte et 211 au dernier jour. Les modèles ne se contredisent que 96 fois sur les deux ans. Les règles à rang local changent réellement 43/42/45 décisions par rapport au croisé.

| Bras | 2020 | 2021 | 2020–21 | Corrigées / ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|---:|---:|
| TWIN | 56.696 % | 55.838 % | 56.403 % | 0 / 0 | 0.24645 | 0.00 |
| implied | 56.255 % | 55.983 % | 56.401 % | 39 / 42 | 0.24650 | -2.27 |
| native | 55.694 % | 54.238 % | 55.096 % | 16 / 27 | 0.24664 | -2.44 |
| equal | 55.547 % | 54.848 % | 55.397 % | 21 / 31 | 0.24653 | -2.85 |
| fixed_train | 56.579 % | 55.983 % | 56.552 % | 38 / 40 | 0.24653 | -1.81 |
| local_mid | 56.313 % | 54.274 % | 55.523 % | 29 / 37 | 0.24660 | -2.55 |
| local_robust | 56.313 % | 54.555 % | 55.674 % | 30 / 37 | 0.24659 | -2.37 |
| local_last | 55.134 % | 56.156 % | 55.774 % | 27 / 33 | 0.24649 | -2.65 |

Chaque rang local ne connaît que les observations strictement précédentes de sa propre paire. Aucune conversion supposée, aucun nouveau seuil appris, aucun ordre ni réserve ouverte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json).
