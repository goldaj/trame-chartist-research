# Le signal de durée ne se reproduit pas en novembre 2021

[Protocole](PROTOCOL.md) · [Code](check.py). Même TRAIN de mars 2020, **28 jours**, aucune retouche de la bande, de l'architecture ou du seuil. ZIP novembre officiels et SHA figés dans le code : 720 heures valides sur chaque paire, 29 jours de prévision appariés avec le témoin retardé. Cibles UTC vérifiées par H1 et hors réserve.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 44,762 % | 0,26044 | 0 / 0 |
| Biais seul | 47,381 % | 0,25893 | 4 / 3 |
| Dernière heure | 37,143 % | 0,26856 | 4 / 6 |
| Fraction des heures | 47,381 % | 0,25856 | 4 / 3 |
| Dernière heure et fraction | 36,905 % | 0,26840 | 3 / 5 |
| Même contenu retardé | 44,524 % | 0,25802 | 2 / 2 |

Le modèle de durée donne **les mêmes 29 directions que le biais seul**. Le 63,10 % exploratoire de décembre n'est pas reproduit, et le petit gain vs TWIN en novembre n'est pas propre au signal. Ne pas promouvoir ni réoptimiser sur ces deux mois. Le résultat ne réfute pas toutes les sources indépendantes de liquidité : celui-ci utilise seulement trois cours exprimés en USDT.

`PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <cache-privé>`. Statistiques issues de [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md), recherche non commerciale, CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours brut, sortie individuelle ou réserve lue.
