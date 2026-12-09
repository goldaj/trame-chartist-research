# H1-797 EURHOURPANEL · L'écart week-end ne se reproduit pas

Sur cinq nouvelles semaines disjointes, les sens EUR et USD sont strictement opposés dans **9,58 %** des heures le week-end (23/240) et **10,25 %** en semaine (61/595). La surfréquence apparue dans [la semaine de janvier 2019](../20261209_s3r_exotic_eurhour/REPORT.md) ne se retrouve que dans **deux semaines sur cinq**, et l'amplitude médiane du rapport implicite n'est plus forte que dans deux semaines sur cinq. Ne pas traiter la règle « divergence plus forte le week-end » comme stable.

| Semaine UTC (lundi) | Directions opposées semaine → week-end | Amplitude médiane implicite, semaine → week-end |
|---|---:|---:|
| 2 janvier 2017 | 20,17 → 20,83 % | 40,82 → 50,41 pb |
| 3 juillet 2017 | 21,85 → 20,83 % | 22,57 → 22,03 pb |
| 1 juillet 2019 | 3,36 → 2,08 % | 11,99 → 11,09 pb |
| 4 janvier 2021 | 3,36 → 4,17 % | 10,42 → 15,25 pb |
| 5 juillet 2021 | 2,52 → 0,00 % | 5,90 → 5,10 pb |

Le témoin vendredi/lundi a une médiane plus forte que les cinq autres jours dans 4/5 semaines, mais davantage de signes opposés dans seulement 1/5. La fréquence de conflits varie davantage **entre** les semaines qu'entre les jours de ce découpage. Rien ne permet d'attribuer l'écart à la devise seule : ce sont des clôtures de transactions, pas des changes simultanés.

**Contrôle source :** 840 heures appariées, volume positif dans les deux cotations ; 835 rendements après retrait de l'initialisation de chaque fenêtre. Les **840 clôtures USD** concordent avec le cache ; 13 ouvertures, un haut et un bas diffèrent. On conserve les deux provenances, pas de fusion silencieuse des champs. Requête publique [OHLC Bitstamp](https://www.bitstamp.net/api/) sur les deux paires, `step=3600&limit=169&end=<lundi suivant en UTC>&exclude_current_candle=true` ; exclusion de la bougie de borne après contrôle. Un premier HTTP 503 EUR (2 janvier 2017) récupéré à la seconde requête identique, aucune date remplacée. 223 861 octets et dix réponses empreintées ; deux lectures du cache produisent exactement la même sortie avec `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/eurhourpanel_h1_797.py exotic797 exotic797/a.json`. Aucun prix brut publié, aucune preuve d'heure de première réception, aucun fit ni réserve.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/eurhourpanel_h1_797.py).
