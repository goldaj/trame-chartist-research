# GRAM — Un triangle BTC/stablecoins ne fixe pas leur ancrage en dollars

| Observations disponibles | Classes de tokens | Classes où un signe reste ambigu | Triplets synthétiques dans ces classes |
|---|---:|---:|---:|
| A/B seul | 17 | 9 | 549/729 |
| A/B, BTC/A, BTC/B | 217 | 97 | 485/729 |
| Triangle et BTC/USD au même instant | 729 | 0 | 0/729 |

Les trois cotations sont des différences de logs, dont la troisième est la somme des deux autres aux conventions de signe du test. Une translation commune de l’ensemble des logs ne change donc aucune des trois valeurs. Exemple : `(A,B,BTC)=(-2,0,3)` et `(0,2,5)` donnent le même triangle ; impossible de trancher entre A sous parité et B au-dessus. Avec un BTC/USD fiable au même instant, soustraire la jambe BTC/A suffit à retrouver A/USD en log, et de même pour B/USD. Une bande bid/ask ou des horloges inégales demanderait des bornes, pas cette conclusion exacte.

Les classes non ambiguës sans ancre sont propres au support borné artificiel : hors de cette boîte, tout triangle admet un déplacement commun assez grand pour changer les deux signes. Il faut nommer les tokens du [pilote USDC/USDT](../20261216_d1_peg_crossing_pressure_gate/REPORT.md) comme des écarts **relatifs**, pas comme une preuve de perte absolue de parité d’une émission. Rejeu `python check.py`, 15 309 contrôles de translation et 729 triplets. Aucun score marché.
