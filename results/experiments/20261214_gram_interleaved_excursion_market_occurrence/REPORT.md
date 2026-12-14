# GRAM : des inclusions existent, mais le faux ordre change leur attribution

| Année | Heures valides | Horloge | Fragments BTC / ETH | Inclusions BTC / ETH | Jours touchés | Écart de dates (heures, vs synchrone) |
|---|---:|---|---:|---:|---:|---:|
| 2020 | 8764 | sync | 157 / 145 | 121 / 105 | 64 | 0 / 0 |
| 2020 | 8764 | btc_first | 157 / 145 | 124 / 115 | 68 | 3 / 10 |
| 2020 | 8764 | eth_first | 157 / 145 | 124 / 107 | 65 | 3 / 2 |
| 2021 | 8743 | sync | 167 / 80 | 136 / 46 | 62 | 0 / 0 |
| 2021 | 8743 | btc_first | 167 / 80 | 139 / 56 | 63 | 3 / 10 |
| 2021 | 8743 | eth_first | 167 / 80 | 141 / 51 | 64 | 5 / 5 |

Les vrais signes horaires fournissent deux séquences mais pas leur éventuel ordre de changement au sein d’une même heure. Les trois traitements retrouvent les mêmes fermetures ; les deux horloges forcées déplacent les inclusions. Le symbole destiné à une expérience H+1/J+1 doit partir de l’horloge simultanée, ou d’une source subhoraire qui certifie la séquence. Ne pas traiter les différents découpages forcés comme des preuves indépendantes. Les totaux portent sur le signe des bougies, pas sur un excursion du prix en continu. Aucun label, score, arbitrage ni réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Empreintes et métriques](metrics.json).
