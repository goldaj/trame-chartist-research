# Primes des stablecoins : une correction nette, pas un gain confirmé

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu CPU : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <cache-privé>`. TRAIN mars 2020, **740 heures** ; MONITOR décembre 2021, **739**. Six SHA officiels figés dans le code. En décembre, deux paires ont une clôture anormale le 24 à 04 h UTC (BUSDUSDT et TUSDUSDT), non réparée. Même support pour tous les bras, au moins deux fermetures successives valides, aucune cible ou origine réservée.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|---:|
| CUT | 56,392 % | 0,24721 | 0 / 0 |
| Recalage constant | 55,496 % | 0,24676 | 9 / 15 |
| Médiane des trois écarts à 1 USDT | 56,406 % | 0,24663 | 18 / 17 |
| Dispersion seule | 56,045 % | 0,24792 | 17 / 20 |
| Les deux | 56,545 % | 0,24761 | 12 / 11 |
| Même contenu retardé | 56,198 % | 0,24695 | 10 / 11 |

Le modèle combiné prend **+0,153 point**, une correction nette seulement, et **dégrade Brier**. La médiane seule ne fait que +0,014 point. Un seul mois de transfert, pas de preuve de gain. Ces cotations sont en USDT, pas en USD ; le prochain audit utile est la comparaison contre des ancres USD indépendantes et la répétition sur périodes fixées avant fit, pas le réglage de la bande sur décembre. Aucun nouveau candidat promu.

Statistiques dérivées de [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md), recherche non commerciale, CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours brut, sortie individuelle ou lecture de réserve.
