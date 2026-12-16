# H+1 — Le volume ne renforce pas le côté de clôture dans la fourchette

| Direction équilibrée | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Direction et majorité de côté seules | 56,382 % | 53,445 % |
| Ajout du contraste de volume | 56,220 % | 53,628 % |
| Volume déphasé | 56,395 % | 53,695 % |

Les 5 327 et 5 351 tokens changés par rotation confirment un témoin actif sur le même vocabulaire de 36 états. La règle ne gagne ni contre CUT ni contre le volume déphasé et son Brier est plus mauvais que celui des deux sur chaque lot. 487/780 réparations contre 538/797 nouvelles erreurs. Le rang de volume est une observation supplémentaire du même marché, pas une preuve de transfert depuis une autre source.

TRAIN 26 279 heures. `PYTHONPATH=. python check.py parent.py loader.py`, parent `e7f10f315261c42d0c0324501eac38d6bacb5002`, loader `10c6180e85ec6d893f128f902da9568d4825835b`. Fixture d’invariance positive d’unité et de rotation. Aucune réserve ni prix individuel.
