# H+1 — Le 10 ans réel à contre-courant ne change aucune direction

Sur 5 520 heures de 2021 appariées, **CUT 53,517 %** et le signe BTC seul **52,007 %**. Ajouter le signe du 10 ans, sa divergence face aux extrémités, son interaction avec BTC ou le placebo retardé conserve **exactement les mêmes décisions que BTC seul**, bien que les probabilités bougent. Contexte : 230 éditions observées, 34 en opposition, soit 816 répétitions horaires ; en TRAIN, seulement 20 éditions en désaccord sur 248. Le nombre d’heures ne multiplie pas les événements macro indépendants.

| Bras | Brier |
|---|---:|
| CUT | **0,247814** |
| BTC seul | 0,251163 |
| + signe 10 ans | 0,251647 |
| + opposition aux extrémités | 0,251178 |
| + opposition en interaction avec BTC | 0,251154 |
| + opposition de l’édition précédente | 0,251473 |

L’absence de décisions changées ne prouve pas l'absence de signal en général, mais ce test n'ajoute pas une correction directionnelle. Archive annuelle officielle 2016 et 2021 ; le lendemain 06 UTC est une porte conventionnelle et non une preuve d'heure ou de millésime d'époque. La [rupture du 6 décembre 2021](https://www.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve) est exclue.

Gel `e82f7d65b251b80668906893f1bcc9dbcade908a`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz CUT_GELÉ.npz REAL_2016.xml REAL_2021.xml`. Pas d'entrée réservée ni de prévision par cas publiée.
