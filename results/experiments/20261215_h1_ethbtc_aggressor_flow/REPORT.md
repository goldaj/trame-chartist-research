# H+1 — Le flux acheteur ETH/BTC ne bat pas le sens brut de CUT

| Précision directionnelle équilibrée BTC/USD | 1er semestre 2021 (4 344 h) | 2e semestre 2021 (4 416 h) |
|---|---:|---:|
| CUT local | 52,64 % | **54,95 %** |
| Recalibration sans source | **52,89 %** | 53,99 % |
| Flux acheteur taker ETH/BTC | 52,87 % | 54,19 % |
| Même flux retardé de 24 h | 52,64 % | 53,56 % |
| Volume ETH/BTC seul | 52,33 % | 54,03 % |

Le flux récent fait mieux que son témoin retardé sur le deuxième lot (+0,62 point, IC mensuel [+0,34 ; +0,96]), mais ne bat pas CUT : +0,23 [−0,80 ; +1,18] puis −0,76 [−1,10 ; −0,39]. Les deux IC reposent sur six mois par lot et restent exploratoires. Sur support commun (4 310 et 4 388 h), le résultat ne change pas : 52,75/54,12 % contre 52,53/54,89 % pour CUT. Le Brier est légèrement meilleur que CUT brut, mais l’avantage ne s’isole pas contre les témoins sur les deux lots. Pas de signal directionnel validé.

Source distincte de Bitstamp : achat taker en unités ETH sur spot ETH/BTC, normalisé par le volume ETH total, sans prix ETH/BTC injecté, d’après le [schéma officiel Binance](https://github.com/binance/binance-public-data#klines). Les 24 ZIP correspondent à leurs checksums. Sept lignes ne respectent pas la clôture standard (dont une clôture antérieure à l’ouverture) ; elles sont rejetées, sans interpolation ni exclusion de cibles. Les bras ETH reviennent à CUT dès qu’une fenêtre nécessaire manque. Garde d’une heure et invariance vérifiée sur des préfixes ; cette garde n’est pas une preuve de l’heure de réception de chaque bougie à l’époque. La bougie ouverte dans 2021 et clôturée exactement au début 2022 est seulement éligible comme fichier source vérifié, jamais lue à une origine retenue. Ni cible ni sélection 2022–26.

Rejeu depuis la racine des données TRAME : fournir le `base.py` épinglé, puis `flock -n ../exotic-cycle.lock env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py ethphase_sources` avec les archives officielles et leurs checksums. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
