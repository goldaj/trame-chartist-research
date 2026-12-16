# H+1 — L’alternance des excursions refermées n’a pas dépassé CUT

| Précision directionnelle équilibrée | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Comptes + signe net de la fenêtre | 56,462 % | 52,844 % |
| Comptes + alternance | 56,308 % | 53,349 % |
| Témoin circulaire | 56,189 % | 52,914 % |

Le code d’alternance change sur 1 434 puis 1 415 heures après rotation, avec exactement 70 états observés dans les deux bras, contre 52 sans alternance. Le Brier réel reste moins bon que CUT sur les deux lots (0,245508 / 0,249154 vs 0,244244 / 0,248220), intervalles appariés entièrement défavorables. Les 546 / 806 corrections sont compensées par 586 / 847 nouvelles erreurs. Les deux avances descriptives sur le témoin circulaire ne font donc pas un remplacement de CUT.

Signe de la somme des 48 corps, dont le dernier close précède l’origine. Une excursion non clôturée contribue au signe net mais pas au token d’excursions closes. TRAIN 26 279 heures. `PYTHONPATH=. python check.py parent.py loader.py`, parent `e7f10f315261c42d0c0324501eac38d6bacb5002`, loader `10c6180e85ec6d893f128f902da9568d4825835b`. Ni réserve, ni prix par cas.
