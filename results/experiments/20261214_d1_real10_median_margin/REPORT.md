# J+1 — Le 10 ans réel s’écarte rarement du mouvement médian

L’écart du 10 ans réel à la médiane des quatre autres maturités dépasse 2 pb dans **10/246 éditions TRAIN** (5 dans chaque sens) et **9/230 éditions MONITOR** (4 négatives, 5 positives). Avec cette marge, aucune des 230 décisions ne change par rapport à BTC seul. L’écart sans marge change 121 décisions, mais reste en dessous de TWIN et n’est pas à choisir après coup.

| Bras | Précision équilibrée |
|---|---:|
| TWIN local | **57,673 %** |
| BTC seul, écart robuste et son retard | 43,830 % chacun |
| + signe du 10 ans | 51,185 % |
| + écart médian sans marge | 51,851 % |

Le Brier de l’écart robuste reproduit le modèle BTC seul (0,250031) et reste sous TWIN en qualité (0,249008). La robustesse diminue le support au point de n'apporter aucune décision dans cette tête ; la variante sans marge ne justifie pas non plus une promotion. Le seuil ±2 pb est un stress pour les rangs, pas une erreur historique mesurée. Délais de publication conservateurs mais pas attestés ; période de méthode commune et cibles comparables. Pas de réserve ni résultat par origine publié.

Gel `711af534bdf84ac11a8a17d7ad3a386ea90a49ea`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz REAL_2016.xml REAL_2021.xml`. Contrôle UTC local passé.
