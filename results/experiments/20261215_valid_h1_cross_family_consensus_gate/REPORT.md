# VALID H1 : les désaccords inter-familles ne livrent pas un routeur à 60 %

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [trois scripts amont](../20261215_valid_h1_cross_family_oracle/REPORT.md). 17 520 h de 2020–21, CUT **55,31 %**.

| Bascule contre CUT | Directions changées | Réparées / dégradées | Score causal | Oracle limité à la porte |
|---|---:|---:|---:|---:|
| Deux tokens s’accordent | 3 950 | 1 803 / 2 147 | 53,23 % | 65,54 % |
| Et famille analogue unanime côté CUT | 1 871 | 851 / 1 020 | 54,28 % | 60,13 % |
| Et les deux tokens ont une marge ≥55 % | 267 | 133 / 134 | 55,28 % | 56,06 % |
| Et les deux tokens ont une marge ≥60 % | 33 | 21 / 12 | **55,36 %** | 55,43 % |
| Majorité des sept | 870 | 402 / 468 | 54,91 % | 57,59 % |

La porte à 60 % de probabilité marginale capte un petit écart de **+0,05 point** sur ce lot (IC apparié [+0,01 ; +0,09]), mais ne change que 33 décisions, ne reproduit pas un IC positif en 2021 seule et son meilleur score avec les réponses ne dépasserait pas **55,43 %**. Ce seuil de probabilité n’est pas l’objectif de 60 % de précision. La porte plus large a davantage de réparations théoriques, mais choisir sur la seule unanimité en détruit plus qu’elle n’en répare. Ne pas promouvoir le réglage exploratoire ni le prendre pour une validation. Réserve 2022–2026 fermée.
