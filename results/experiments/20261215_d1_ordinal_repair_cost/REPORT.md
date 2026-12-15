# D1 · Le coût ordinal gagne en 2020 et tombe à 50,26 % en 2021

| Bras | 2020 (366 jours) | 2021 (364 jours) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours et amplitudes | 57,847 % | 52,456 % |
| Longueurs ordinales | 58,910 % | 50,257 % |
| Votes de signes | 56,432 % | 51,124 % |
| Longueurs après rotation | 55,636 % | 51,930 % |

Le bras ordinal répare 24 décisions et en dégrade 18 en 2020 (+2,215 points ; IC95 % −2,205 à +6,551), puis 15 et 35 en 2021 (−5,582 points ; IC95 % −9,430 à −2,015). Son Brier est inférieur à TWIN les deux années : bonne illustration que la perte probabiliste et la décision à seuil fixe peuvent désigner deux choix différents. Pas de transfert du gain directionnel, pas de réajustement après lecture. 358/357 fenêtres d'entrée complètes, repli TWIN ailleurs, 356 origines TRAIN.

Précontrôle UTC (dont passages d'heure), fixtures de monotonie, mutation tardive et trou passés. [Protocole](PROTOCOL.md) fixé au commit `412f28e6e414af5cfb41da7cab55e4b984e8ba79`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. Aucune ouverture réservée, aucune décision de marché.