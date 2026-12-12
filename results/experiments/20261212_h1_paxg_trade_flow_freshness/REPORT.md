# H1 — Le flux acheteur PAXG change des décisions, sans gain net

[Protocole avant analyse](PROTOCOL.md) · [Contrôle des cinq heures malformées avant fit](PREFLIGHT.md) · [Code](check.py). 16 archives horaires spot PAXG/USDT de [Binance Data Vision](https://github.com/binance/binance-public-data), septembre 2020 à décembre 2021, vérifiées par couples ZIP/CHECKSUM. PAXG en USDT n'est ni XAU/USD ni une série avant sa cotation. Cibles BTC/USD Bitstamp **8 760 heures en 2021**, dont **8 407 couvertes** et 353 en repli commun. TRAIN 2 699 heures couvertes, embargo vingt heures. Pas de jointure sur la bougie PAXG finissant à l'origine. Sur les heures couvertes, 4 043 soldes acheteurs positifs et 4 364 négatifs.

| Ajout à CUT | BA | Δ BA vs CUT (IC95 % par mois) | Réparées / ajoutées | Brier |
|---|---:|---:|---:|---:|
| Aucun | 53,807 % | — | — | — |
| Flux acheteur et interaction activité | 53,807 % | −0,0003 [−0,127 ; +0,134] pt | 19 / 19 | 0,248232 |
| Activité seule | 53,657 % | −0,150 [−0,458 ; +0,238] pt | 58 / 73 | 0,248193 |
| Prix PAXG seul | 53,726 % | −0,081 [−0,285 ; +0,138] pt | 28 / 35 | 0,248188 |
| Flux retardé d'un jour en plus | 53,784 % | −0,023 [−0,126 ; +0,091] pt | 12 / 14 | 0,248225 |

**Aucun gain de direction** : le flux répare autant de cas qu'il n'en dégrade, sans améliorer davantage selon les poids des classes. Le nombre d'opérations ou l'activité seule ne suffisent pas non plus. Le résultat ne décrit pas l'or physique ni un flux hors Binance et ne justifie pas de réglage sur le même lot. Des signes de flux différents des prix ne constituent pas une preuve de prévisibilité.

Reproduction depuis la racine des entrées gelées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. Le code vérifie 16 empreintes ZIP, les minutes de clôture à la milliseconde, les sources du flux, l'embargo et les origines. Aucun prix, cas individuel ni accès à la réserve.