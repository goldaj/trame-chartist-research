# WORLD — Identité des pairs, états de fraîcheur et délai artificiel

**Conclusion : pas de transport robuste.** 288 évaluations, 168/168 témoins reproduits à l'identique sur leurs mesures historiques, 120 nouveaux bras, deux replays identiques SHA-256 0dbe236f05379e3605a8101a294195b011f450887e75b838e7bae7b1d764cbe6. 16 archives SHA-256, 564 préfixes, 160 TRAIN par actif. Les délais sont des scénarios artificiels, pas des dates réelles de réception qualifiées. BA en %.

| Scénario | Actif | DEV | LAST | COUNT8 | CARRY | FULL-ID | CARRY-ID | FRESH-ID | STALE-ID | MASK-ID |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rotated-fixed | BTC | 2019 | 51.005 | 47.367 | 51.751 | 50.457 | 53.049 | 51.005 | 53.049 | 51.751 |
| rotated-fixed | BTC | 2020 | 57.362 | 55.636 | 51.611 | 56.286 | 51.654 | 57.362 | 51.654 | 51.611 |
| rotated-fixed | ETH | 2019 | 56.510 | 51.904 | 52.065 | 56.245 | 53.522 | 55.667 | 53.522 | 52.065 |
| rotated-fixed | ETH | 2020 | 55.271 | 51.169 | 54.216 | 54.760 | 56.943 | 55.286 | 56.943 | 54.216 |
| rotated-fixed | XRP | 2019 | 58.100 | 53.899 | 52.104 | 58.198 | 53.688 | 56.787 | 53.688 | 52.104 |
| rotated-fixed | XRP | 2020 | 56.684 | 51.982 | 56.320 | 54.337 | 56.409 | 57.087 | 56.409 | 56.320 |
| rotated-fixed | LTC | 2019 | 53.709 | 54.032 | 52.185 | 59.084 | 54.910 | 55.728 | 54.910 | 52.185 |
| rotated-fixed | LTC | 2020 | 53.245 | 55.104 | 53.639 | 52.539 | 52.061 | 53.929 | 52.061 | 53.639 |
| weekly-outage | BTC | 2019 | 51.005 | 47.367 | 51.253 | 50.457 | 50.557 | 53.019 | 51.124 | 49.262 |
| weekly-outage | BTC | 2020 | 57.362 | 55.636 | 56.945 | 56.286 | 56.439 | 48.592 | 50.828 | 51.926 |
| weekly-outage | ETH | 2019 | 56.510 | 51.904 | 52.525 | 56.245 | 54.521 | 54.197 | 54.344 | 53.620 |
| weekly-outage | ETH | 2020 | 55.271 | 51.169 | 53.554 | 54.760 | 53.460 | 50.009 | 50.368 | 48.986 |
| weekly-outage | XRP | 2019 | 58.100 | 53.899 | 55.988 | 58.198 | 56.373 | 49.163 | 53.899 | 55.158 |
| weekly-outage | XRP | 2020 | 56.684 | 51.982 | 57.840 | 54.337 | 54.934 | 50.789 | 49.757 | 52.044 |
| weekly-outage | LTC | 2019 | 53.709 | 54.032 | 52.763 | 59.084 | 57.928 | 53.093 | 52.297 | 51.569 |
| weekly-outage | LTC | 2020 | 53.245 | 55.104 | 50.167 | 52.539 | 53.121 | 49.072 | 48.033 | 47.643 |
| staggered-delay | BTC | 2019 | 51.005 | 47.367 | 50.923 | 50.457 | 53.331 | 52.652 | 53.083 | 51.172 |
| staggered-delay | BTC | 2020 | 57.362 | 55.636 | 55.391 | 56.286 | 56.725 | 52.217 | 53.314 | 53.439 |
| staggered-delay | ETH | 2019 | 56.510 | 51.904 | 54.003 | 56.245 | 53.865 | 56.629 | 51.318 | 52.279 |
| staggered-delay | ETH | 2020 | 55.271 | 51.169 | 51.898 | 54.760 | 51.429 | 54.136 | 50.283 | 51.291 |
| staggered-delay | XRP | 2019 | 58.100 | 53.899 | 60.649 | 58.198 | 56.855 | 58.009 | 55.716 | 55.814 |
| staggered-delay | XRP | 2020 | 56.684 | 51.982 | 55.912 | 54.337 | 51.526 | 53.013 | 53.807 | 55.228 |
| staggered-delay | LTC | 2019 | 53.709 | 54.032 | 54.512 | 59.084 | 55.255 | 52.432 | 55.413 | 52.575 |
| staggered-delay | LTC | 2020 | 53.245 | 55.104 | 53.549 | 52.539 | 51.180 | 50.074 | 51.041 | 52.539 |

- BTC : identité fraîche à délai fixe reproduit complètement LAST 57,362 % récent. Les pannes hebdomadaires amplifient la rareté des signatures : FRESH-ID 48,592 vs CARRY 56,945 et LAST 57,362 (borne −12,276 pp vs LAST). CARRY-ID décalé 56,725 % vs CARRY 55,391 (borne −0,610 pp), sous LAST. Les états plus détaillés ne suffisent pas.
- LTC FULL-ID 2019 59,084 % : bornes +1,889 / +1,647 pp vs LAST/COUNT, et positive vs FULL/CARRY/UNKNOWN. Ce bras ne dépend pas du scénario de réception : les trois répétitions sont la **même décision** et ne sont pas trois preuves. En 2020–21 52,539 % vs LAST53,245 et COUNT55,104 ; pas de transport. Le seul nouveau bras positif contre les témoins sur une fenêtre n'est pas un gain qualifié.
- XRP CARRY décalé 60,649 % en 2019 (témoin déjà observé), 55,912 en 2020–21. CARRY-ID 56,855 puis 51,526 : désagréger n'améliore pas le résultat. 8/24 MASK-ID exactement CARRY, 4/24 FRESH-ID exactement UNKNOWN. Les états individuels sont sensibles au support ; aucune promotion. Pas de nouvelle série, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)
