# H+1 : token joint stablecoin et témoin d'immobilité

8538 heures WARM et 8581/8759 heures MONITOR couvertes ; repli systématique CUT hors support. 

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| factor | 53.488 % | 256 / 280 | 0.24821 | -0.81 |
| btc_eth_block | 53.632 % | 384 / 395 | 0.24832 | -0.88 |
| joint | 53.815 % | 499 / 494 | 0.24832 | -0.65 |
| peg_shuffled | 53.638 % | 403 / 414 | 0.24853 | -0.78 |
| shrunk | 53.622 % | 478 / 485 | 0.24874 | -0.85 |
| last_joint | 53.624 % | 406 / 421 | 0.24835 | -1.09 |
| neutral_only | 53.772 % | 183 / 183 | 0.24846 | -0.29 |

Le joint change 659 décisions par rapport au produit des facteurs. Le signe nul décrit une égalité ouverture/clôture, pas l’absence de mouvement pendant la bougie ni une preuve de parité du stablecoin. Comparaison exploratoire, aucun réglage après MONITOR. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json).
