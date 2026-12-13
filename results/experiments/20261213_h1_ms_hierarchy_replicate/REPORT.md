# H1 · Le certificat milliseconde se retrouve sur les deux répliques

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py BTCUSDT-trades-2021-11-DD.zip 2021-11-DD` avec le CHECKSUM officiel. Identité à l'[essai du 1/11](../20261213_h1_ms_hierarchy_second/REPORT.md), seule la date UTC devient un argument.

| Jour | Exécutions | Secondes avec précédent | Indécidables par histogramme seconde | Indécidables avec ordre partiel ms |
|---|---:|---:|---:|---:|
| 8 novembre 2021 | 2349581 | 86340 | 82942 (96.06 %) | 43 (0.050 %) |
| 22 novembre 2021 | 1624768 | 86191 | 80272 (93.13 %) | 34 (0.039 %) |

Sur les deux jours, **163 137** des 163 214 ambiguïtés de la seconde sont résolues sans trier artificiellement les exécutions de même milliseconde. IDs contigus, contrôles synthétiques inchangés, aucun verdict certain contradictoire avec l'ordre des IDs. Avec le premier jour, 241 104 cas ambigus à la seconde contre 114 à la milliseconde sur 258 536 secondes. Les trois jours sont prescrits, pas un échantillon indépendant de régimes ; l’ordre d’ID ne certifie pas la disponibilité en direct. Aucun score prédictif, aucun label ni réserve. Digests : `b29a2cbbb7338b4033738d61171d4c630b1a0b971369e056e76b61ef5997b7dd` et `11a4081001727b4a0d478124c80d67500deb60b2ef7cc4caa63e0e102fab340f`.