# J+1 · L’aire du retour par saut ne transfère pas

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | TWIN | Aire du retour par saut | Réparées / ajoutées | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|
| 2017–19 | 2020, 366 j | 56,696 % | 56,193 % | 8 / 9 | −2,092 pts |
| 2017–19 | 2021, 364 j | 55,838 % | 53,652 % | 3 / 11 | −3,302 pts |
| 2020 | 2021, 364 j | 55,838 % | 54,972 % | 15 / 18 | −3,006 pts |

À fit long, **140 / 122** fermetures, et l’aire s’oppose au sens de clôture 47 / 46 fois. Les pas unitaires n’émettent jamais, comme prévu. Le pas de clôture, aux mêmes fronts, atteint **56,119 %** au fit court 2021 mais sur seulement **trois décisions changées** (2/1, q05 −0,529 point) et ne bat pas TWIN au fit long. Ni le premier saut ni le retour simple ne transfèrent. Les métriques probables et les variations du nombre d’émissions ne suffisent pas à promouvoir ce découpage. Réserve fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (empreintes dans le code). Aucun exemple de marché ni prévision unitaire publiée.