# D1 · Le délai d’activité réduit la dégradation, mais reste sous TWIN

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours/amplitudes seuls | 57,847 % | 52,456 % |
| Expiration civile | 54,898 % | 51,601 % |
| Expiration active | 56,490 % | 53,555 % |
| Active avec garde civile de cinq heures | 55,783 % | 53,579 % |
| Horloge active, délais lus en mouvements | 56,637 % | 52,419 % |

L’horloge active fait mieux que l'expiration civile, mais reste sous TWIN les deux années. En 2021 elle répare 16 décisions et en dégrade 24 (IC95 % vs TWIN −5,209 à +0,225). Elle laisse subsister 286/3 089 et 202/3 311 annulations de signes âgés de plus de trois heures. La garde hybride change la liste d'annulations sur seulement 16 et 2 fenêtres, sans dépasser le repère. Même dates pour tous les bras, pas d'action d'ordre.

[Protocole](PROTOCOL.md) fixé à `b78fa7a88f47975218425cea69ad8a065eb20f04`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. 356 cas TRAIN, 358/357 fenêtres disponibles et TWIN de repli ailleurs. Précontrôle UTC, préfixes, trous et mutations passés. Réserve fermée.