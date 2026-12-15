# BTC H+1 : résoudre les égalités de l’écho ne bat pas CUT

Sur les mêmes **17 520 heures**, le départage par paires adjacentes fait tomber les ex æquo de **4 465 à 2 452** et change le donneur sur 1 130 dates ; les non-adjacentes laissent 2 463 ex æquo et changent 1 083 donneurs. Les **2 093** matchs exacts sont conservés dans les trois variantes.

| Variante | BA | Décisions changées vs écho initial | Réparations / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,308 % | — | — |
| Écho initial | 55,165 % | 0 | 106 / 131 |
| Moyenne des suites ex æquo | 55,188 % | 24 | 112 / 133 |
| Priorité adjacente | 55,193 % | 35 | 105 / 125 |
| Témoin non adjacent | 55,131 % | 28 | 111 / 142 |

Le meilleur bras reste sous CUT, et le Brier est plus mauvais pour chacun. IC mensuel de la priorité adjacente contre CUT [−0,347 ; +0,120] point. Cette passe confirme que réduire les collisions et même modifier des décisions ne veut pas dire réparer les bonnes. La référence globale reste 55,714 % sur 43 800 origines, différente du CUT local. Rejeu initial, cas d’égalité synthétique et garde de disponibilité réussis, aucune donnée 2022–26 ni prévision unitaire publiée. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
